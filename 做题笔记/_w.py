# -*- coding: utf-8 -*-
import json, io, sys
rec = [{
  "date": "2026-11-29",
  "pid": "P5706",
  "name": "【深基2.例8】再分肥宅水",
  "status": "AC",
  "minutes": "10",
  "tags": "浮点除法、保留三位小数、整数乘法",
  "subs": [{"status": "AC", "note": "21:11:59 93B，105ms / 4.40MB，100 分 —— 一次通过"}],
  "stuck": "无，一次过",
  "next": "看到保留 3 位小数，直接写 f-string 的 :.3f，不要先 round 再 print",
  "ai": {
    "知识点": ["一行读入多个数", "浮点除法", "f-string 保留小数", "整数与浮点的区别"],
    "术语": [
      ["input().split()", "把一行按空格切开，'7.5 3' 变成 ['7.5','3']"],
      ["map(float, ...)", "把切出来的每一段都转成小数"],
      ["f-string 的 :.3f", "冒号后面 .3f 表示保留 3 位小数并四舍五入"],
      ["int(x)", "把小数截断成整数（不是四舍五入），人数/个数一定要转"]
    ],
    "逐行讲解": [
      "t, n = map(float, input().split()) 一行读入饮料量 t 和人数 n",
      "print(f\"{t / n:.3f}\") 每人分到的毫升数，保留 3 位小数",
      "print(int(n) * 2) 每人 2 个杯子，总共 n*2 个，必须输出整数"
    ],
    "每次提交": ["只提交一次 93B：105ms / 4.40MB，直接 AC"],
    "模板": "t, n = map(float, input().split())\nprint(f\"{t / n:.3f}\")\nprint(int(n) * 2)",
    "易混点": "n 如果是 float，n*2 会输出 6.0 而不是 6；涉及个数的变量读完立刻 int()",
    "一句话改进": "先分清哪些变量是量（可带小数）、哪些是个数（必须整数），读入时就分好类型"
  }
}]
with io.open("今日记录.json", "w", encoding="utf-8") as f:
    json.dump(rec, f, ensure_ascii=False, indent=2)
print("已写 今日记录.json，条数", len(rec))