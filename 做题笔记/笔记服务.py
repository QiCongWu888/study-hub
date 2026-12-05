# -*- coding: utf-8 -*-
"""洛谷做题笔记：本地小工具
双击 笔记工具.bat 打开页面，填一题、点保存，自动写出 Markdown 笔记 + 汇总页。
只用标准库。
"""
import json
import os
import re
import subprocess
import sys
import threading
import urllib.request
import webbrowser
from datetime import date, datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "记录.json"
DIARY = BASE / "日报"
INDEX = BASE / "题解.html"
SITE = BASE.parent  # D:\学习总站
PORT = 8766

DIARY.mkdir(exist_ok=True)
KEYFILE = BASE / "api-key.txt"
AI_MODEL = "deepseek-chat"
AI_URL = "https://api.deepseek.com/chat/completions"


def load_key():
    k = (os.environ.get("DEEPSEEK_API_KEY") or "").strip()
    if k:
        return k
    if KEYFILE.exists():
        for line in KEYFILE.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                return line
    return ""


AI_SYS_BASIC = (
    "你是带大一新生的算法课助教。这道是入门题，学生可能连英文和语法都不熟。只输出 JSON："
    "{\"知识点\":[\"4-6 条\"],"
    "\"术语\":[[\"英文/函数名\",\"中文意思 + 为什么用它\"],...],"
    "\"逐行讲解\":[\"把解法拆成 3-6 步，每步说这一步在干什么、对应哪行代码\",...],"
    "\"每次提交\":[\"第1次WA的通俗解释，指出代码里最可能写错的地方\",...],"
    "\"模板\":\"可以直接套用的 5-10 行 Python 骨架\","
    "\"一句话改进\":\"...\"}"
)
AI_SYS_ADV = (
    "你是算法竞赛教练。这道题有难度，别写完整代码，只给思路。只输出 JSON："
    "{\"知识点\":[\"用到的算法与数据结构\"],"
    "\"思路\":[\"拆解成 3-5 步：怎么想出来的、为什么选这个做法\",\"...\"],"
    "\"复杂度\":\"时间/空间\","
    "\"边界与陷阱\":[\"...\"],"
    "\"每次提交\":[\"第1次WA最可能的原因\",...],"
    "\"一句话改进\":\"...\"}"
)
AI_SYS = AI_SYS_BASIC  # 兼容旧引用


def guess_level(pid, name=""):
    """返回 basic / adv：入门题细讲，进阶题讲思路。"""
    p = (pid or "").upper()
    n = name or ""
    if p.startswith("B") or "深基" in n or "入门" in n or p in ("P1000", "P1001"):
        return "basic"
    digits = "".join(ch for ch in p if ch.isdigit())
    if digits:
        n = int(digits)
        if n <= 1299 or 5700 <= n <= 5799:
            return "basic"
    return "adv"


def ai_note(rec, key):
    if not key:
        return None
    lvl = guess_level(rec.get("pid"), rec.get("name"))
    payload = {
        "pid": rec.get("pid"), "name": rec.get("name"), "tags": rec.get("tags"),
        "status": rec.get("status"), "minutes": rec.get("minutes"),
        "subs": rec.get("subs"), "stuck": rec.get("stuck"), "next": rec.get("next"),
        "难度": "入门题（要讲细：英文术语、每一行代码、可套用模板）" if lvl == "basic" else "进阶题（只讲思路，不要给完整代码）",
    }
    body = {
        "model": AI_MODEL,
        "temperature": 0.3,
        "response_format": {"type": "json_object"},
        "messages": [
            {"role": "system", "content": AI_SYS_BASIC if lvl == "basic" else AI_SYS_ADV},
            {"role": "user", "content": "做题记录：" + json.dumps(payload, ensure_ascii=False)},
        ],
    }
    req = urllib.request.Request(
        AI_URL,
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json", "Authorization": "Bearer " + key},
    )
    with urllib.request.urlopen(req, timeout=90) as r:
        j = json.loads(r.read().decode("utf-8"))
    txt = j["choices"][0]["message"]["content"]
    return json.loads(txt)


def load():
    if DATA.exists():
        try:
            return json.loads(DATA.read_text(encoding="utf-8"))
        except Exception:
            return []
    return []


def save_all(rows):
    DATA.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")


def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def stat_items(rows):
    n = len(rows)
    ac = sum(1 for r in rows if r.get("status") == "AC")
    subs = sum(len(r.get("subs") or []) for r in rows)
    first_ac = sum(1 for r in rows if (r.get("subs") or [{}])[0].get("status") == "AC")
    pts = {}
    for r in rows:
        for p in split_tags(r.get("tags")):
            pts[p] = pts.get(p, 0) + 1
    fail = {}
    for r in rows:
        for s in (r.get("subs") or []):
            st = (s.get("status") or "").upper()
            if st in ("WA", "RE", "TLE", "MLE", "CE", "UKE") and st:
                fail[st] = fail.get(st, 0) + 1
    return {
        "n": n, "ac": ac, "subs": subs, "first_ac": first_ac,
        "rate": round(first_ac / n * 100) if n else 0,
        "points": sorted(pts.items(), key=lambda x: -x[1])[:8],
        "fail": sorted(fail.items(), key=lambda x: -x[1]),
    }


def split_tags(s):
    if not s:
        return []
    return [x.strip() for x in re.split(r"[,，、;；]+", str(s)) if x.strip()]


def c_notes(r):
    v = r.get("cnote") or []
    if isinstance(v, str):
        v = [x.strip() for x in v.splitlines() if x.strip()]
    return [str(x).strip() for x in v if str(x).strip()]


def md_one(r):
    subs = r.get("subs") or []
    lines = [f"### {r.get('pid','?')} {r.get('name','')} ｜ {r.get('status','?')} ｜ {r.get('minutes','?')} 分钟"]
    if r.get("tags"):
        lines.append(f"- 知识点：{r['tags']}")
    if subs:
        lines.append("- 提交记录：")
        for i, s in enumerate(subs, 1):
            note = (s.get("note") or "").strip().replace("\n", " ")
            lines.append(f"  {i}. {s.get('status','?')} —— {note}")
    if r.get("stuck"):
        lines.append(f"- 卡在哪：{r['stuck']}")
    if r.get("next"):
        lines.append(f"- 下次遇到同类先做：{r['next']}")
    if r.get("c"):
        lines.extend(["", "```c", str(r["c"]).strip(), "```"])
    for x in c_notes(r):
        lines.append(f"- C 要点：{x}")
    if r.get("cdiff"):
        lines.extend(["", "| 差别在哪 | Python | C |", "| --- | --- | --- |"])
        for d in r["cdiff"]:
            lines.append("| " + str(d[0]) + " | `" + str(d[1]) + "` | `" + str(d[2]) + "` |")
    if r.get("sols"):
        lines.extend(["", "### 同一道题的几种思路", ""])
        for i, sj in enumerate(r["sols"], 1):
            lang = "c" if "C" in str(sj[1]) else "python"
            lines.append("**思路 " + str(i) + " · " + str(sj[0]) + "**（" + str(sj[1]) + " · " + str(sj[2]) + "）")
            lines.extend(["", "```" + lang, str(sj[3]).strip(), "```", "", str(sj[4]), ""])
    if r.get("variants"):
        lines.extend(["### 举一反三", "", "| 变形 | 要改什么 | 用哪条思路 |", "| --- | --- | --- |"])
        for v in r["variants"]:
            lines.append("| " + str(v[0]) + " | " + str(v[1]) + " | " + str(v[2]) + " |")
    ai = r.get("ai") or {}
    if ai:
        lines.append("")
        lines.append("**AI 复盘**")
        if ai.get("知识点"):
            lines.append("- 真正用到的知识点：" + "、".join(map(str, ai["知识点"])))
        if ai.get("术语"):
            lines.append("- 术语对照：")
            for pair in ai["术语"]:
                if isinstance(pair, (list, tuple)) and len(pair) >= 2:
                    lines.append(f"  - `{pair[0]}` ＝ {pair[1]}")
                else:
                    lines.append(f"  - {pair}")
        if ai.get("思路"):
            lines.append("- 思路：")
            for i, s in enumerate(ai["思路"], 1):
                lines.append(f"  {i}. {s}")
        if ai.get("逐行讲解"):
            lines.append("- 一步一步：")
            for i, s in enumerate(ai["逐行讲解"], 1):
                lines.append(f"  {i}. {s}")
        if ai.get("复杂度"):
            lines.append(f"- 复杂度：{ai['复杂度']}")
        if ai.get("边界与陷阱"):
            lines.append("- 边界与陷阱：" + "；".join(map(str, ai["边界与陷阱"])))
        for i, d in enumerate(ai.get("每次提交") or [], 1):
            lines.append(f"- 第 {i} 次：{d}")
        if ai.get("易混点"):
            lines.append(f"- 最易搞错：{ai['易混点']}")
        if ai.get("模板"):
            lines.extend(["", "```python", str(ai["模板"]).strip(), "```"])
        if ai.get("一句话改进"):
            lines.append(f"- 下次先做：{ai['一句话改进']}")
    return "\n".join(lines)


def write_diary(d):
    rows = [r for r in load() if r.get("date") == d]
    if not rows:
        f = DIARY / f"{d}.md"
        if f.exists():
            f.unlink()
        return None
    st = stat_items(rows)
    out = [f"# {d} 做题笔记", ""]
    out.append(f"共 {st['n']} 题，一次过 {st['first_ac']} 题（{st['rate']}%），提交 {st['subs']} 次。")
    if st["fail"]:
        out.append("提交状态分布：" + "、".join(f"{k} {v}" for k, v in st["fail"]))
    if st["points"]:
        out.append("今天碰到的知识点：" + "、".join(f"{k}({v})" for k, v in st["points"]))
    out.append("")
    for r in rows:
        out.append(md_one(r))
        out.append("")
    out.append("## 今天最该改的一件事")
    worst = None
    for r in rows:
        subs = r.get("subs") or []
        if len(subs) > 1 or (subs and subs[0].get("status") != "AC"):
            if worst is None or len(subs) > len(worst.get("subs") or []):
                worst = r
    if worst is not None:
        out.append(f"{worst.get('pid','?')} {worst.get('name','')} 花了 {len(worst.get('subs') or [])} 次提交。"
                   f"下次同类题先做：{worst.get('next') or '先手写样例再写代码'}")
    elif st["fail"]:
        out.append(f"最多的提交结果是 {st['fail'][0][0]}。")
    else:
        out.append("全部一次过，明天加一档难度。")
    f = DIARY / f"{d}.md"
    f.write_text("\n".join(out), encoding="utf-8")
    return f


def _css():
    return ('body{font:16px/1.75 -apple-system,"Segoe UI","Microsoft YaHei",sans-serif;max-width:860px;margin:0 auto;'
            'padding:16px 16px 60px;background:#f5f6f8;color:#1f2328}a{color:#1a5fb4;text-decoration:none}'
            'h1{font-size:22px;margin:8px 0}h2{font-size:17px;margin:26px 0 8px;color:#1f2328;border-left:3px solid #1a5fb4;padding-left:8px}'
            '.top{background:#fff;border:1px solid #e3e6ea;border-radius:10px;padding:12px 14px;margin:10px 0}'
            '.top b{color:#1a5fb4}.k{display:inline-block;background:#eaf1fb;color:#1c4f8f;border-radius:4px;padding:1px 7px;margin:3px 4px 0 0;font-size:12px}'
            '.card{background:#fff;border:1px solid #e3e6ea;border-radius:10px;padding:12px 14px;margin:12px 0;box-shadow:0 1px 2px rgba(16,24,40,.04)}'
            '.hd{display:flex;flex-wrap:wrap;gap:8px;align-items:baseline}'
            '.pid{font-weight:700;color:#1f2328}.nm{color:#3d444d}.st{font-size:12px;padding:1px 8px;border-radius:10px}'
            '.ac{background:#e6f4ea;color:#1a7f37}.wa{background:#fdecea;color:#c0392b}'
            '.meta{font-size:12px;color:#6b7280;margin:4px 0 8px}'
            '.sec{font-size:13px;color:#6b7280;margin:10px 0 4px;font-weight:600}'
            'ul{margin:4px 0 0 18px;padding:0}li{margin:2px 0}'
            '.ai{background:#f4f8ff;border:1px solid #d8e5f8;border-radius:8px;padding:8px 12px;margin-top:10px}'
            '.ai .t{color:#1a5fb4;font-size:12px;font-weight:700;margin-bottom:4px}'
            '.cbox{background:#fbfdf9;border:1px solid #d9e8cf;border-radius:8px;padding:10px 12px;margin-top:10px}'
            '.cbox .sec{color:#4b7a34}'
            '.cnote{font-size:13px;color:#4b5563;margin:4px 0 0}'
            '.dim{color:#6b7280;font-size:12px}'
            'pre{background:#f6f8fa;border:1px solid #e3e6ea;border-radius:8px;padding:10px;overflow:auto;font-size:13px}'
            'code{font-family:Consolas,Menlo,monospace}'
            '.nav{display:flex;gap:10px;flex-wrap:wrap;margin:10px 0 4px}'
            '.nav a{display:inline-block;padding:9px 15px;border-radius:10px;background:#fff;border:1px solid #e3e6ea;font-weight:600}'
            '.nav a.on{background:#1a5fb4;color:#fff;border-color:#1a5fb4}'
            'table{border-collapse:collapse;width:100%;margin:6px 0 10px;font-size:14px}'
            'th,td{border:1px solid #e3e6ea;padding:6px 8px;text-align:left;vertical-align:top}th{background:#f5f6f8;font-weight:600}'
            '.big{display:flex;gap:12px;flex-wrap:wrap;margin:14px 0}'
            '.big a{flex:1 1 240px;display:block;background:#fff;border:1px solid #e3e6ea;border-radius:12px;padding:16px 18px}'
            '.big a b{display:block;font-size:18px;color:#1f2328;margin-bottom:4px}'
            '.big a span{font-size:13px;color:#6b7280}'
            '.big a.p{border-left:4px solid #1a5fb4}.big a.c{border-left:4px solid #4b7a34}'
            '@media(max-width:640px){body{font-size:15px}.card{padding:10px 12px}}')


def _nav(active):
    items = [("题解.html", "总览"),
             ("题解-Python.html", "Python 版"),
             ("题解-C.html", "C 版"),
             ("../index.html", "回总站")]
    out = ["<div class='nav'>"]
    for href, txt in items:
        cls = " class='on'" if href == active else ""
        out.append("<a href='" + href + "'" + cls + ">" + txt + "</a>")
    out.append("</div>")
    return "".join(out)


def _page(title, active, body):
    return "\n".join(['<!doctype html><meta charset="utf-8">',
                      "<title>" + title + "</title>",
                      '<meta name="viewport" content="width=device-width,initial-scale=1">',
                      "<style>" + _css() + "</style>",
                      _nav(active)] + body +
                     ["<script>if(location.hostname==='127.0.0.1'){setInterval(()=>location.reload(),20000);}</script>"])


def _head_card(r):
    h = []
    cls = "ac" if r.get("status") == "AC" else "wa"
    h.append("<div class='card'><div class='hd'>"
             "<span class='pid'>" + esc(r.get("pid", "")) + "</span>"
             "<span class='nm'>" + esc(r.get("name", "")) + "</span>"
             "<span class='st " + cls + "'>" + esc(r.get("status", "")) + "</span></div>")
    h.append("<div class='meta'>" + esc(r.get("minutes", "?")) + " 分钟 · 提交 "
             + str(len(r.get("subs") or [])) + " 次</div>")
    if split_tags(r.get("tags")):
        h.append("<div>" + "".join("<span class='k'>" + esc(t) + "</span>"
                                   for t in split_tags(r.get("tags"))) + "</div>")
    subs = r.get("subs") or []
    if subs:
        h.append("<div class='sec'>提交记录</div><ul>")
        for s in subs:
            h.append("<li><b>" + esc(s.get("status", "")) + "</b>　" + esc(s.get("note", "")) + "</li>")
        h.append("</ul>")
    if r.get("stuck"):
        h.append("<div class='sec'>卡在哪</div><div>" + esc(r["stuck"]) + "</div>")
    if r.get("next"):
        h.append("<div class='sec'>下次遇到同类先做</div><div>" + esc(r["next"]) + "</div>")
    return h


def _ai_block(r):
    h = []
    ai = r.get("ai") or {}
    if not ai:
        return h
    lvl = guess_level(r.get("pid"), r.get("name"))
    tag = "复盘 · 入门题细讲" if lvl == "basic" else "复盘 · 讲思路"
    h.append("<div class='ai'><div class='t'>" + tag + "</div>")
    if ai.get("知识点"):
        h.append("<div class='sec'>真正用到的知识点</div><ul>"
                 + "".join("<li>" + esc(x) + "</li>" for x in ai["知识点"]) + "</ul>")
    if ai.get("术语"):
        h.append("<div class='sec'>术语 / 英文对照</div><ul>"
                 + "".join(("<li><code>" + esc(p[0]) + "</code>　" + esc(p[1]) + "</li>")
                           if isinstance(p, (list, tuple)) and len(p) >= 2 else ("<li>" + esc(p) + "</li>")
                           for p in ai["术语"]) + "</ul>")
    if ai.get("思路"):
        h.append("<div class='sec'>思路</div><ol>"
                 + "".join("<li>" + esc(x) + "</li>" for x in ai["思路"]) + "</ol>")
    if ai.get("逐行讲解"):
        h.append("<div class='sec'>一步一步</div><ol>"
                 + "".join("<li>" + esc(x) + "</li>" for x in ai["逐行讲解"]) + "</ol>")
    if ai.get("复杂度"):
        h.append("<div class='sec'>复杂度</div><div>" + esc(ai["复杂度"]) + "</div>")
    if ai.get("边界与陷阱"):
        h.append("<div class='sec'>边界与陷阱</div><ul>"
                 + "".join("<li>" + esc(x) + "</li>" for x in ai["边界与陷阱"]) + "</ul>")
    if ai.get("每次提交"):
        h.append("<div class='sec'>每次提交错在哪</div><ul>"
                 + "".join("<li>" + esc(x) + "</li>" for x in ai["每次提交"]) + "</ul>")
    if ai.get("易混点"):
        h.append("<div class='sec'>最容易搞错</div><div>" + esc(ai["易混点"]) + "</div>")
    if ai.get("模板"):
        h.append("<div class='sec'>可以套用的金架（Python）</div><pre><code>"
                 + esc(ai["模板"]).strip() + "</code></pre>")
    if ai.get("一句话改进"):
        h.append("<div class='sec'>下次先做</div><div>" + esc(ai["一句话改进"]) + "</div>")
    h.append("</div>")
    return h


def _c_block(r):
    h = []
    if not r.get("c"):
        return h
    h.append("<div class='cbox'><div class='sec'>C 语言写法</div><pre><code>"
             + esc(str(r["c"]).strip()) + "</code></pre>")
    for x in c_notes(r):
        h.append("<div class='cnote'>· " + esc(x) + "</div>")
    if r.get("cdiff"):
        h.append("<div class='sec'>和 Python 的差别</div>"
                 "<table><tr><th>差别在哪</th><th>Python 怎么做</th><th>C 必须怎么做</th></tr>")
        for d in r["cdiff"]:
            h.append("<tr><td>" + esc(d[0]) + "</td><td><code>" + esc(d[1])
                     + "</code></td><td><code>" + esc(d[2]) + "</code></td></tr>")
        h.append("</table>")
    h.append("</div>")
    return h


def _sols_block(r, lang):
    h = []
    if not r.get("sols"):
        return h
    keep = []
    for sj in r["sols"]:
        lg = str(sj[1] if len(sj) > 1 else "")
        is_c = ("c" in lg.lower() and "python" not in lg.lower())
        if (lang == "c") == is_c:
            keep.append(sj)
    if not keep:
        return h
    h.append("<div class='sols'><div class='sec'>同一道题的几种解法</div>")
    for i, sj in enumerate(keep, 1):
        h.append("<div class='sol'><div><b>解法 " + str(i) + " · " + esc(sj[0])
                 + "</b> <span class='dim'>" + esc(sj[1]) + " · " + esc(sj[2]) + "</span></div>")
        h.append("<pre><code>" + esc(str(sj[3]).strip()) + "</code></pre>")
        h.append("<div class='cnote'>" + esc(sj[4]) + "</div></div>")
    h.append("</div>")
    return h


def _variants_block(r):
    h = []
    if not r.get("variants"):
        return h
    h.append("<div class='sec'>举一反三（换成这些场景还写得出来吗）</div>")
    h.append("<table><tr><th>变形</th><th>要改什么</th><th>用哪条思路</th></tr>")
    for v in r["variants"]:
        h.append("<tr><td>" + esc(v[0]) + "</td><td>" + esc(v[1]) + "</td><td>" + esc(v[2]) + "</td></tr>")
    h.append("</table>")
    return h


QUICK = [("读一个整数", "n = int(input())", "int n; scanf(\"%d\", &n);"),
         ("读两个整数", "a, b = map(int, input().split())", "int a, b; scanf(\"%d%d\", &a, &b);"),
         ("读小数", "x = float(input())", "double x; scanf(\"%lf\", &x);"),
         ("读一个字符", "c = input().strip()", "char c; scanf(\" %c\", &c);"),
         ("读一整行（含空格）", "s = input()", "char s[100]; gets 已废弃，用 fgets(s, 100, stdin);"),
         ("输出整数", "print(n)", "printf(\"%d\\n\", n);"),
         ("输出保留 3 位小数", "print(f\"{x:.3f}\")", "printf(\"%.3f\\n\", x);"),
         ("补零到 2 位", "f\"{k:02d}\" / str(k).zfill(2)", "printf(\"%02d\", k);"),
         ("for 循环 0..n-1", "for i in range(n):", "for (int i = 0; i < n; i++) {"),
         ("for 循环 n..1", "for i in range(n, 0, -1):", "for (int i = n; i >= 1; i--) {"),
         ("整除", "n // 2", "n / 2（int 相除自带取整）"),
         ("取余", "n % 2", "n % 2"),
         ("字符串长度", "len(s)", "strlen(s)  需 #include <string.h>"),
         ("字符串反转", "s[::-1]", "用 for 从 len-1 往前搬字符"),
         ("列表/数组判空", "if not a:", "int a[10], n = 0; 用 n 记个数")]


def write_index():
    rows = sorted(load(), key=lambda r: (r.get("date", ""), r.get("pid", "")), reverse=True)
    st = stat_items(rows)
    byday = {}
    for r in rows:
        byday.setdefault(r.get("date", ""), []).append(r)
    dates = sorted(byday, reverse=True)

    # ---------- 总览页 ----------
    land = ["<h1>做题笔记</h1>"]
    land.append("<div class='top'><b>累计 " + str(st["n"]) + " 题</b>，一次过 "
                + str(st["first_ac"]) + " 题（" + str(st["rate"]) + "%），提交 "
                + str(st["subs"]) + " 次。"
                + ("　提交结果：" + "、".join(k + " " + str(v) for k, v in st["fail"]) if st["fail"] else "")
                + "</div>")
    np_ = sum(1 for r in rows if r.get("sols") and any(
        "python" in str(sj[1]).lower() for sj in r["sols"]))
    nc = sum(1 for r in rows if r.get("c"))
    land.append("<div class='big'>"
                "<a class='p' href='题解-Python.html'><b>Python 版 →</b>"
                "<span>" + str(np_) + " 道题的 Python 写法、术语对照、逐行讲解、可套用骨架</span></a>"
                "<a class='c' href='题解-C.html'><b>C 版 →</b>"
                "<span>" + str(nc) + " 道题的 C 代码、C 要点、和 Python 的差别</span></a>"
                "</div>")
    land.append("<div class='top'><div style='font-size:13px;color:#6b7280;margin-bottom:4px'>"
                "两个页面各看一半：复习 Python 去 Python 版，交 C 作业去 C 版</div>"
                "<div style='font-size:13px;color:#6b7280'>日期：" + "、".join(dates) + "</div></div>")
    land.append("<details><summary>Python 与 C 对照速查（" + str(len(QUICK)) + " 条）</summary><table>")
    land.append("<tr><th>要做的事</th><th>Python</th><th>C</th></tr>")
    for a_, b_, c_ in QUICK:
        land.append("<tr><td>" + esc(a_) + "</td><td><code>" + esc(b_) + "</code></td><td><code>"
                    + esc(c_) + "</code></td></tr>")
    land.append("</table><div class='cnote'>C 的入口永远是 <code>#include &lt;stdio.h&gt;</code> + "
                "<code>int main(void) { ... return 0; }</code>；scanf 的变量（数组名除外）前面都要加 "
                "<code>&amp;</code>。</div></details>")
    INDEX.write_text(_page("做题笔记 · 总览", "题解.html", land), encoding="utf-8")

    # ---------- 各语言页 ----------
    for lang, fname, title, active in (("py", "题解-Python.html", "做题笔记 · Python 版", "题解-Python.html"),
                                       ("c", "题解-C.html", "做题笔记 · C 版", "题解-C.html")):
        body = ["<h1>" + ("Python 版" if lang == "py" else "C 版") + "</h1>",
                "<div class='top'>" + ("Python 写法 · 术语对照 · 逐行讲解" if lang == "py"
                                       else "C 代码 · C 要点 · 和 Python 的差别")
                + "　<b>" + str(st["n"]) + "</b> 题</div>"]
        if lang == "c":
            body.append("<div class='top' style='font-size:13px;color:#6b7280'>"
                        "写 C 作业时看这一页：每题先看代码，再看下面的要点和差别表。</div>")
        for d in dates:
            day = byday[d]
            ds = stat_items(day)
            body.append("<h2>" + d + "　" + str(ds["n"]) + " 题 · 提交 " + str(ds["subs"])
                        + " 次 · 一次过 " + str(ds["first_ac"]) + "</h2>")
            for r in day:
                card = _head_card(r)
                if lang == "py":
                    card += _ai_block(r)
                    card += _sols_block(r, "py")
                    card += _variants_block(r)
                else:
                    card += _c_block(r)
                    card += _sols_block(r, "c")
                    card += _variants_block(r)
                card.append("</div>")
                body += card
        if not rows:
            body.append("<p style='color:#6b7280'>还没有记录。双击「笔记工具.bat」，记一题看看。</p>")
        (BASE / fname).write_text(_page(title, active, body), encoding="utf-8")

    return str(INDEX)


FORM = """<!doctype html><html lang="zh"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>记一题</title>
<style>
:root{color-scheme:light}
body{font:16px/1.6 -apple-system,"Segoe UI","Microsoft YaHei",sans-serif;max-width:760px;margin:0 auto;padding:16px;background:#f5f6f8;color:#1f2328}
h1{font-size:20px;margin:4px 0 12px}
label{display:block;font-size:13px;color:#6b7280;margin:10px 0 4px}
input,textarea{width:100%;box-sizing:border-box;background:#fff;border:1px solid #d6dae0;border-radius:6px;color:#1f2328;padding:8px;font:inherit}
textarea{min-height:52px;resize:vertical}
.row{display:flex;gap:8px}.row>*{flex:1}
button{background:#1f6feb;color:#fff;border:0;border-radius:6px;padding:10px 16px;font-size:15px;margin-top:14px;cursor:pointer}
button.ghost{background:#e9ecef;color:#1f2328}
.sub{background:#fff;border:1px solid #e3e6ea;border-radius:8px;padding:10px;margin:8px 0}
.sub .h{display:flex;gap:8px;align-items:center;font-size:13px;color:#6b7280}
.sub select{width:110px;background:#fff;color:#1f2328;border:1px solid #d6dae0;border-radius:6px;padding:4px}
#out{margin-top:16px;padding:12px;border-radius:8px;background:#fff;border:1px solid #e3e6ea;white-space:pre-wrap;font-size:14px;display:none}
.tip{font-size:13px;color:#6b7280;margin-top:8px}
</style>
<h1>记一题 · 洛谷做题笔记</h1>
<form id="f">
 <div class="row">
  <div><label>日期</label><input name="date" value="__TODAY__"></div>
  <div><label>题号</label><input name="pid" placeholder="P1001"></div>
 </div>
 <label>题目名</label><input name="name" placeholder="A+B Problem">
 <div class="row">
  <div><label>知识点（逗号分隔）</label><input name="tags" placeholder="模拟, 多组输入, 字符串"></div>
  <div><label>用时(分钟)</label><input name="minutes" placeholder="15"></div>
 </div>
 <div class="row">
  <div><label>最终结果</label>
   <select name="status" style="width:100%;background:#fff;color:#1f2328;border:1px solid #d6dae0;border-radius:6px;padding:8px">
    <option>AC</option><option>未过</option><option>看题解才会</option></select></div>
  <div><label>提交次数</label><input name="nsub" value="1"></div>
 </div>
 <div id="subs"></div>
 <button type="button" class="ghost" onclick="addSub()">+ 再加一次提交</button>
 <label>卡在哪（一句话）</label><input name="stuck" placeholder="没注意到要多组输入">
 <label>下次遇到同类先做什么</label><input name="next" placeholder="先看输入格式是不是多组">
  <label>C 语言写法（可选，复习用）</label><textarea name="c" style="min-height:120px;font-family:Consolas,monospace" placeholder="int n; scanf(&quot;%d&quot;, &amp;n);&#10;printf(&quot;%d
&quot;, n*2);"></textarea>
  <label>C 要点（一行一条）</label><textarea name="cnote" placeholder="scanf 后面必须写 &amp;n&#10;%d 对应 int，%f 对应 float，%lf 对应 double"></textarea>
 <button type="submit">保存并生成笔记</button>
</form>
<div id="out"></div>
<p class="tip">保存后自动写：<code>做题笔记\\日报\\日期.md</code> 和 <code>做题笔记\\题解.html</code>。
勾选下面的按钮可顺手同步到手机版。</p>
<p class="tip" id="st">AI：检测中…</p>
<button type="button" class="ghost" onclick="push()">同步到手机版</button>
<script>
const S=["AC","WA","RE","TLE","MLE","CE","未提交"];
function addSub(status){
  const d=document.createElement("div");d.className="sub";
  d.innerHTML='<div class="h">第 <b class="i"></b> 次提交 <select>'+S.map(s=>'<option'+(s===status?' selected':'')+'>'+s+'</option>').join("")+
    '</select> <button type="button" class="ghost" style="margin:0;padding:2px 8px" onclick="this.closest(\\'.sub\\').remove();renum()">删</button></div>'+
    '<textarea placeholder="错在哪：具体到哪一行/哪个数，比如 没处理 EOF；数组开小；下标越界"></textarea>';
  document.getElementById("subs").appendChild(d);renum();
}
function renum(){[...document.querySelectorAll(".sub .i")].forEach((e,k)=>e.textContent=k+1);
  document.querySelector("[name=nsub]").value=document.querySelectorAll(".sub").length;}
document.querySelector("[name=nsub]").addEventListener("change",e=>{
  const n=Math.max(1,Math.min(12,parseInt(e.target.value)||1));
  const box=document.getElementById("subs");const cur=box.querySelectorAll(".sub").length;
  for(let i=cur;i<n;i++)addSub();for(let i=cur;i>n;i--)box.lastElementChild.remove();renum();});
addSub("WA");
document.getElementById("f").addEventListener("submit",async ev=>{
  ev.preventDefault();const fd=new FormData(ev.target);const o={};
  fd.forEach((v,k)=>{if(k!=="nsub")o[k]=v;});
  o.subs=[...document.querySelectorAll(".sub")].map(d=>({status:d.querySelector("select").value,note:d.querySelector("textarea").value}));
  const r=await fetch("/api/save",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(o)});
  const j=await r.json();const out=document.getElementById("out");out.style.display="block";
  out.textContent=j.ok?("已保存："+j.file+"\\n\\n"+j.summary):("失败："+j.error);
});
async function push(){
  const out=document.getElementById("out");out.style.display="block";out.textContent="同步中…";
  const r=await fetch("/api/push",{method:"POST"});const j=await r.json();
  out.textContent=j.ok?"已同步，手机 1 分钟后可见":"同步失败："+j.error;
}
fetch("/api/status").then(r=>r.json()).then(j=>{
  document.getElementById("st").textContent = j.ai
    ? "AI：已接入 DeepSeek，保存时自动写复盘（知识点 / 每次提交错在哪 / 易混点）"
    : "AI：未接入。把 DeepSeek 的 key 存成 api-key.txt（本目录）就自动写复盘；现在先出规则版。";
}).catch(()=>{});
</script></html>"""


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _send(self, code, body, ctype="application/json; charset=utf-8"):
        data = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path.startswith("/api/status"):
            self._send(200, json.dumps({"ai": bool(load_key())}, ensure_ascii=False))
        elif self.path.startswith("/"):
            self._send(200, FORM.replace("__TODAY__", date.today().isoformat()), "text/html; charset=utf-8")
        else:
            self._send(404, "{}")

    def do_POST(self):
        n = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(n).decode("utf-8") if n else "{}"
        try:
            if self.path == "/api/push":
                return self._push()
            o = json.loads(raw)
            rows = load()
            o["date"] = o.get("date") or date.today().isoformat()
            o["subs"] = [s for s in (o.get("subs") or []) if (s.get("status") or s.get("note"))]
            key = load_key()
            if key:
                try:
                    o["ai"] = ai_note(o, key)
                except Exception as e:
                    o["aiErr"] = str(e)[:150]
            rows.append(o)
            save_all(rows)
            f = write_diary(o["date"])
            write_index()
            today = [r for r in rows if r.get("date") == o["date"]]
            st = stat_items(today)
            summary = (f"今天 {st['n']} 题，一次过 {st['first_ac']} 题（{st['rate']}%），提交 {st['subs']} 次。\n"
                       + ("提交结果：" + "、".join(f"{k} {v}" for k, v in st["fail"]) + "\n" if st["fail"] else "")
                       + ("知识点：" + "、".join(k for k, _ in st["points"]))
                       + f"\n\n笔记文件：{f}")
            self._send(200, json.dumps({"ok": True, "file": str(f), "summary": summary}, ensure_ascii=False))
        except Exception as e:
            self._send(200, json.dumps({"ok": False, "error": str(e)}, ensure_ascii=False))

    def _push(self):
        try:
            subprocess.run(["git", "add", "-A"], cwd=str(SITE), capture_output=True, timeout=60)
            subprocess.run(["git", "-c", "user.name=启明",
                            "-c", "user.email=qicongwu888@users.noreply.github.com",
                            "commit", "-m", "notes: " + datetime.now().strftime("%Y-%m-%d %H:%M")],
                           cwd=str(SITE), capture_output=True, timeout=60)
            p = subprocess.run(["git", "push", "origin", "main"], cwd=str(SITE),
                               capture_output=True, timeout=180)
            ok = p.returncode == 0
            self._send(200, json.dumps({"ok": ok, "error": "" if ok else p.stderr.decode("utf-8", "ignore")[-300:]},
                                       ensure_ascii=False))
        except Exception as e:
            self._send(200, json.dumps({"ok": False, "error": str(e)}, ensure_ascii=False))


def main():
    write_index()
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), H)
    url = f"http://127.0.0.1:{PORT}/"
    print(f"笔记工具已启动：{url}")
    print("关掉这个黑窗口就停止。")
    threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
