// 由 build/make_hacker_plan.py 生成；改时间窗请改脚本重跑
window.SEC_PLAN = {
 "start": "2026-12-14",
 "totalWeeks": 48,
 "phases": [
  {
   "i": 0,
   "name": "阶段 0 · 地基",
   "weeks": [
    1,
    2
   ],
   "goal": "能看懂一次完整请求：从输入 URL 到返回 HTML，中间经过谁、能被谁改。",
   "out": "手写一份《HTTP 一次请求的完整过程》笔记 + Burp 能抓到本机流量"
  },
  {
   "i": 1,
   "name": "阶段 1 · PortSwigger 核心",
   "weeks": [
    3,
    16
   ],
   "goal": "把 Web 十类基础漏洞各打通一遍，每个漏洞至少做 3 个 lab。",
   "out": "60 个 lab + 每个漏洞一篇 300 字笔记"
  },
  {
   "i": 2,
   "name": "阶段 2 · 工具链与 CTF",
   "weeks": [
    17,
    30
   ],
   "goal": "从「会点」到「能打」：熟练 Burp/nmap/ffuf，开始打 CTF Web 题。",
   "out": "3 场 CTF + 3 篇 writeup + DVWA 全通"
  },
  {
   "i": 3,
   "name": "阶段 3 · 实战与作品",
   "weeks": [
    31,
    42
   ],
   "goal": "把技术变成可展示的东西：开源工具、SRC 合法众测、证书二选一。",
   "out": "1 个自己写的扫描/报告工具 + 1 份完整渗透报告 + 证书"
  },
  {
   "i": 4,
   "name": "阶段 4 · 求职",
   "weeks": [
    43,
    48
   ],
   "goal": "把前 42 周变成简历和面试话术。",
   "out": "作品集网站 + 简历 + 3 次模拟面试"
  }
 ],
 "weeks": [
  {
   "w": 1,
   "theme": "HTTP 与代理：请求/响应报文、状态码、Cookie、同源策略",
   "act": "读 MDN HTTP 概览；用 DevTools 看 3 个真实请求",
   "out": "画出一次请求的时序图",
   "labs": 0
  },
  {
   "w": 2,
   "theme": "Burp Suite 装好并抓包：Proxy / Repeater / Intruder",
   "act": "装 Community 版，抓本机 + 一个靶场流量",
   "out": "Repeater 改参数看到响应变化",
   "labs": 0
  },
  {
   "w": 3,
   "theme": "信息收集与攻击面",
   "act": "PortSwigger: Information disclosure 前 3 个 lab",
   "out": "3 lab",
   "labs": 3
  },
  {
   "w": 4,
   "theme": "SQL 注入 · 基础",
   "act": "SQL injection 前 4 个 lab；理解 UNION 与布尔盲注",
   "out": "4 lab + 笔记",
   "labs": 7
  },
  {
   "w": 5,
   "theme": "SQL 注入 · 进阶",
   "act": "盲注、时间盲注、sqlmap 原理（只在自己靶场用）",
   "out": "2 lab + 手写盲注脚本",
   "labs": 9
  },
  {
   "w": 6,
   "theme": "认证漏洞",
   "act": "Authentication：用户名枚举、暴力破解防护、MFA 绕过",
   "out": "3 lab",
   "labs": 12
  },
  {
   "w": 7,
   "theme": "会话与 JWT",
   "act": "alg=none、密钥爆破、kid 注入",
   "out": "3 lab",
   "labs": 15
  },
  {
   "w": 8,
   "theme": "访问控制 / IDOR",
   "act": "水平越权、垂直越权、基于参数的访问控制",
   "out": "4 lab",
   "labs": 19
  },
  {
   "w": 9,
   "theme": "XSS · 反射与存储",
   "act": "反射型、存储型、上下文与编码",
   "out": "4 lab",
   "labs": 23
  },
  {
   "w": 10,
   "theme": "XSS · DOM 与 CSP",
   "act": "DOM 型、CSP 绕过思路",
   "out": "2 lab + 一段可复现 payload",
   "labs": 25
  },
  {
   "w": 11,
   "theme": "CSRF 与 SSRF",
   "act": "CSRF token 绕过、SSRF 打内网与云元数据",
   "out": "4 lab",
   "labs": 29
  },
  {
   "w": 12,
   "theme": "命令注入与文件上传",
   "act": "OS command injection、上传绕过与解析",
   "out": "4 lab",
   "labs": 33
  },
  {
   "w": 13,
   "theme": "路径穿越 / XXE / 反序列化",
   "act": "三者各 2 lab，理解「数据当代码」这一类",
   "out": "6 lab",
   "labs": 39
  },
  {
   "w": 14,
   "theme": "业务逻辑与信息泄露",
   "act": "逻辑漏洞（改价、绕过流程）、信息泄露",
   "out": "3 lab",
   "labs": 42
  },
  {
   "w": 15,
   "theme": "API 测试：IDOR in API、GraphQL 入门",
   "act": "API testing 前 3 lab",
   "out": "3 lab",
   "labs": 45
  },
  {
   "w": 16,
   "theme": "阶段复盘 + 补漏",
   "act": "把没打通的 lab 补完，写一篇阶段总结",
   "out": "一篇总结",
   "labs": 46
  },
  {
   "w": 17,
   "theme": "工具链：nmap / ffuf / subfinder / httpx",
   "act": "在靶场跑一遍完整信息收集流程",
   "out": "一份侦察报告",
   "labs": 46
  },
  {
   "w": 18,
   "theme": "Burp 进阶：Intruder 四种攻击类型、Match & Replace",
   "act": "用 Intruder 跑一次口令爆破（自己靶场）",
   "out": "写清四种模式区别",
   "labs": 46
  },
  {
   "w": 19,
   "theme": "DVWA 低难度全通",
   "act": "DVWA: low 全部模块",
   "out": "截图记录",
   "labs": 50
  },
  {
   "w": 20,
   "theme": "DVWA 中高难度",
   "act": "DVWA: medium + high",
   "out": "写 2 篇记录",
   "labs": 54
  },
  {
   "w": 21,
   "theme": "OWASP Juice Shop 前 20 关",
   "act": "按官方 score board 打",
   "out": "20 关",
   "labs": 60
  },
  {
   "w": 22,
   "theme": "Juice Shop 21–40 关",
   "act": "继续",
   "out": "再 20 关",
   "labs": 66
  },
  {
   "w": 23,
   "theme": "CTF Web 入门：BUUCTF / CTFHub",
   "act": "打 10 道 Web 简单题",
   "out": "10 题 + 3 篇 writeup",
   "labs": 68
  },
  {
   "w": 24,
   "theme": "CTF 专项：PHP 特性与绕过",
   "act": "PHP 弱类型、变量覆盖、伪协议",
   "out": "5 题",
   "labs": 71
  },
  {
   "w": 25,
   "theme": "CTF 专项：反序列化",
   "act": "pickle 与 fastjson 基本利用",
   "out": "3 题",
   "labs": 73
  },
  {
   "w": 26,
   "theme": "第一次线上 CTF",
   "act": "报名 CTFtime 上一场 24h 比赛，只求做完 2 题",
   "out": "参赛截图 + 复盘",
   "labs": 75
  },
  {
   "w": 27,
   "theme": "复盘：把 CTF 题变成工具",
   "act": "把重复步骤写成脚本",
   "out": "1 个脚本进 GitHub",
   "labs": 75
  },
  {
   "w": 28,
   "theme": "SQL 注入读写文件（自己靶场）",
   "act": "load_file、into outfile 的条件",
   "out": "2 lab",
   "labs": 77
  },
  {
   "w": 29,
   "theme": "提权基础（Linux 命令与 SUID）",
   "act": "在线靶场过 3 台 Linux 提权机器",
   "out": "3 台 + 笔记",
   "labs": 80
  },
  {
   "w": 30,
   "theme": "编写第一版扫描器（Python + requests）",
   "act": "只扫自己靶场：目录、参数反射、简单注入探测",
   "out": "代码 push",
   "labs": 80
  },
  {
   "w": 31,
   "theme": "扫描器加规则：从规则到报告",
   "act": "把误报降下来，输出 Markdown 报告",
   "out": "能出一条完整报告",
   "labs": 82
  },
  {
   "w": 32,
   "theme": "渗透报告写作规范",
   "act": "找 2 份公开报告仿写结构",
   "out": "1 份模板",
   "labs": 82
  },
  {
   "w": 33,
   "theme": "补天 / 漏洞盒子 SRC（授权范围内）",
   "act": "读范围说明，只测允许的资产",
   "out": "提交 1 条（不管中不中）",
   "labs": 84
  },
  {
   "w": 34,
   "theme": "CORS / 点击劫持 / WebSocket",
   "act": "PortSwigger 对应模块",
   "out": "4 lab",
   "labs": 88
  },
  {
   "w": 35,
   "theme": "缓存投毒与请求走私（了解即可）",
   "act": "读原理 + 2 lab",
   "out": "能讲清区别",
   "labs": 90
  },
  {
   "w": 36,
   "theme": "WAF 绕过思路",
   "act": "编码、分块、大小写、注释",
   "out": "3 个绕过案例",
   "labs": 92
  },
  {
   "w": 37,
   "theme": "综合靶场 1：从侦察到报告",
   "act": "选一个可下载的 VulnHub 靶机",
   "out": "完整报告",
   "labs": 94
  },
  {
   "w": 38,
   "theme": "综合靶场 2：同类再打一次，计时",
   "act": "目标 4 小时内完成",
   "out": "用时记录",
   "labs": 96
  },
  {
   "w": 39,
   "theme": "证书调研与报名（二选一）",
   "act": "eJPT 或 CompTIA Security+，看预算",
   "out": "定下来 + 报名",
   "labs": 96
  },
  {
   "w": 40,
   "theme": "证书备考 1：考纲对照",
   "act": "把考纲拆成 20 个点，对照自己的 lab 记录",
   "out": "清单",
   "labs": 98
  },
  {
   "w": 41,
   "theme": "证书备考 2：模拟题 + 弱项补",
   "act": "只补弱项",
   "out": "模拟达标",
   "labs": 100
  },
  {
   "w": 42,
   "theme": "第二次线上 CTF：目标进前 100",
   "act": "赛前分工，赛后复盘",
   "out": "排名截图",
   "labs": 102
  },
  {
   "w": 43,
   "theme": "作品集网站：把 48 周变成一页（含 3 篇 writeup 链接）",
   "act": "列出：lab 数、CTF、工具、报告、writeup",
   "out": "上线",
   "labs": 102
  },
  {
   "w": 44,
   "theme": "简历：安全岗版本",
   "act": "STAR 写法，量化到数字",
   "out": "1 页简历",
   "labs": 102
  },
  {
   "w": 45,
   "theme": "模拟面试 1：漏洞原理口述",
   "act": "随机抽 10 个漏洞，你说原理和修复",
   "out": "录音回听",
   "labs": 102
  },
  {
   "w": 46,
   "theme": "模拟面试 2：给一个请求，找问题",
   "act": "15 分钟盲测",
   "out": "口述记录",
   "labs": 102
  },
  {
   "w": 47,
   "theme": "投递：安全实习生 / 渗透测试实习",
   "act": "先投 10 家，记录反馈",
   "out": "10 份投递",
   "labs": 102
  },
  {
   "w": 48,
   "theme": "复盘与第二年规划",
   "act": "这一年哪块最弱？下一年补哪块？",
   "out": "一页总结",
   "labs": 102
  }
 ],
 "windows": {
  "1": [],
  "2": [
   [
    21,
    40,
    25,
    "学",
    "看一个知识点"
   ]
  ],
  "3": [
   [
    13,
    0,
    25,
    "学",
    "午间 25 分钟"
   ]
  ],
  "4": [
   [
    21,
    40,
    25,
    "学",
    "看一个知识点"
   ]
  ],
  "5": [
   [
    16,
    30,
    50,
    "练",
    "周五没课，打 lab"
   ]
  ],
  "6": [
   [
    9,
    0,
    50,
    "学",
    "周六第一块"
   ],
   [
    10,
    0,
    50,
    "练",
    "周六第二块：做题"
   ],
   [
    11,
    0,
    50,
    "记",
    "周六第三块：写笔记/writeup"
   ]
  ],
  "0": [
   [
    9,
    0,
    50,
    "练",
    "周日第一块：打 lab"
   ],
   [
    10,
    0,
    50,
    "记",
    "周日第二块：补漏 + 写 3 行"
   ],
   [
    21,
    0,
    15,
    "记",
    "睡前复盘"
   ]
  ]
 },
 "earn": {
  "split": 30,
  "sources": [
   [
    "比赛奖金",
    "蓝桥杯 / 校内赛 / CTF 线上赛",
    "校赛几百 · 省赛 1000–3000",
    "最近，3–6 个月"
   ],
   [
    "接单",
    "小程序 / 爬虫 / 数据处理（同学、社团、老师介绍）",
    "首单 300–800",
    "3 个月内"
   ],
   [
    "SRC 漏洞奖励",
    "补天 / 漏洞盒子（只投授权范围）",
    "单条 100–3000",
    "6 个月以上"
   ]
  ],
  "milestones": [
   [
    10,
    "能写出第一份漏洞报告",
    "先练笔，不投出去"
   ],
   [
    25,
    "可以合法投出第一条 SRC",
    "报告能复现才算数"
   ],
   [
    50,
    "第一笔到账 → 用它 30% 奖励自己",
    "不设固定金额，赚多少奖多少"
   ],
   [
    100,
    "累计到账 ¥3000",
    "这才叫能靠它挣钱"
   ]
  ],
  "rules": [
   "家人零出资，奖励钱只能来自外面。",
   "收入到账才兑现，没到账就是一张欠条。",
   "只花 30%，剩下 70% 留买设备 / 报证书 / 应急。",
   "每一笔收入都要记进「外快账本」，记不清来源的不算。"
  ]
 },
 "rules": [
  [
   "最小单元 25 分钟",
   "坐下、开 Burp、打开 lab，就算开始。不要求「学完」，只要求「开始」。"
  ],
  [
   "一周最多跳过一次",
   "跳过的当天在周日第二块补回来；补不回来记一次「跳过」，月底看总数。"
  ],
  [
   "不许开新坑",
   "同时只打 Web 安全一条线。想学逆向/二进制，写进「以后想做」清单，48 周后再看。"
  ],
  [
   "只写能复现的笔记",
   "每条笔记必须有：环境、步骤、payload、为什么成功。没有复现步骤的不算笔记。"
  ],
  [
   "合规红线",
   "只打授权靶场（PortSwigger / THM / HTB / VulnHub）和你自己名下的资产；SRC 只测官方声明范围。未授权测试在国内属违法，别拿未来赌一时手痒。"
  ]
 ],
 "resources": [
  [
   "PortSwigger Web Security Academy",
   "https://portswigger.net/web-security",
   "主线：免费、有 lab、进度能勾，是这条路的骨架"
  ],
  [
   "TryHackMe",
   "https://tryhackme.com/",
   "补路径和徽章，房间有评分"
  ],
  [
   "Hack The Box",
   "https://www.hackthebox.com/",
   "进阶机器，免费额度够用"
  ],
  [
   "picoCTF",
   "https://picoctf.org/",
   "新手 CTF，题目带提示"
  ],
  [
   "CTFtime",
   "https://ctftime.org/",
   "找比赛、看 writeup"
  ],
  [
   "OWASP Juice Shop",
   "https://owasp.org/www-project-juice-shop/",
   "能打穿的综合靶场，自带计分板"
  ],
  [
   "DVWA",
   "https://github.com/digininja/DVWA",
   "本地起，四种难度"
  ],
  [
   "《白帽子讲 Web 安全》",
   "书：吴翰清",
   "建立整体观，别当手册读"
  ],
  [
   "《Web 安全深度剖析》",
   "书：张炳帅",
   "配合 PortSwigger 查漏"
  ],
  [
   "《黑客与画家》",
   "书：Paul Graham",
   "不是技术书，是想清楚为什么做这行"
  ]
 ]
};
