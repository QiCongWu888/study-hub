# -*- coding: utf-8 -*-
"""把「从洛谷抓到的当日提交」写进笔记库，并重新生成日报 / 题解页 / 推送手机版。

用法（由助手在每天 22:00 调用）：
    python 记一笔.py 今日记录.json
JSON 格式：[{"date":"2026-11-29","pid":"P5704","name":"字母转换","status":"AC",
            "minutes":"8","tags":"字符、ASCII","subs":[{"status":"AC","note":"15:32 一次过"}]}]
同一天同一题会覆盖旧记录；旧记录里已有的 ai 复盘会保留。
"""
import importlib.util as u
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = HERE.parent


def notes_module():
    s = u.spec_from_file_location("notes", HERE / "笔记服务.py")
    m = u.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def merge(rows, new):
    for r in new:
        keep_ai = None
        for old in rows:
            if old.get("date") == r.get("date") and old.get("pid") == r.get("pid"):
                keep_ai = old.get("ai")
                rows.remove(old)
                break
        if keep_ai and not r.get("ai"):
            r["ai"] = keep_ai
        rows.append(r)
    rows.sort(key=lambda x: (x.get("date", ""), x.get("pid", "")))
    return rows


def push():
    cmds = [
        ["git", "add", "-A"],
        ["git", "-c", "user.name=启明", "-c", "user.email=qicongwu888@users.noreply.github.com",
         "commit", "-m", "notes: 自动抓取"],
        ["git", "push", "origin", "main"],
    ]
    for c in cmds:
        p = subprocess.run(c, cwd=str(SITE), capture_output=True, timeout=180)
        if c[1] == "push":
            return p.returncode == 0, p.stderr.decode("utf-8", "ignore")[-200:]
    return False, ""


def main():
    if len(sys.argv) < 2:
        print("用法: python 记一笔.py 今日记录.json")
        return 1
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    m = notes_module()
    rows = merge(m.load(), data)
    m.save_all(rows)
    days = sorted({r.get("date") for r in data if r.get("date")})
    for d in days:
        m.write_diary(d)
    m.write_index()
    ok, err = push()
    print(f"写入 {len(data)} 条，日期 {days}，推送{'成功' if ok else '失败 ' + err}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
