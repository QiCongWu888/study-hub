# -*- coding: utf-8 -*-
import io, json

SOLS = {}
VARIANTS = {}

SOLS["B2005"] = [
 ("两层循环逐个打印", "Python", "O(n^2)",
  '''c = input().strip()
for i in range(3):
    print(" " * (2 - i) + c * (2 * i + 1))''',
  "最直白：空格用字符串乘，字符也用乘"),
 ("先拼再右对齐", "Python", "O(n^2)",
  '''c = input().strip()
for i in range(3):
    w = 2 * i + 1
    print((c * w).rjust(w + (2 - i)))''',
  "rjust 把补空格和打印合成一步；换成 n 行只要改 range 和 2-i 的基数"),
 ("两层 for 打印", "C", "O(n^2)",
  '''#include <stdio.h>
int main(){
    char c; scanf(" %c", &c);
    for (int i = 0; i < 3; i++){
        for (int j = 0; j < 2 - i; j++) printf(" ");
        for (int j = 0; j < 2 * i + 1; j++) printf("%c", c);
        printf("\\n");
    }
    return 0;
}''',
  "C 没有字符串乘法，空格和字符都靠循环"),
]
VARIANTS["B2005"] = [
 ("n 行三角形（不固定 3 行）", "range(3) 改 range(n)，空格数改成 n-1-i", "思路 1、2"),
 ("菱形（上下两个三角形）", "上半 n 行递增、下半 n-1 行递减", "思路 1"),
 ("数字塔 1/121/12321", "把 i 转字符串再镜像拼接", "思路 1"),
]

SOLS["P5703"] = [
 ("直接相乘", "Python", "O(1)",
  '''a, b = map(int, input().split())
print(a * b)''',
  "Python 整数无上限，1e18 甚至 1e100 都能直接算"),
 ("选够大的类型", "C", "O(1)",
  '''#include <stdio.h>
int main(){
    long long a, b;
    scanf("%lld%lld", &a, &b);
    printf("%lld\\n", a * b);
    return 0;
}''',
  "10^9 × 10^9 = 10^18 超过 int 的 2.1e9，必须 long long"),
 ("取模防溢出", "C", "O(1)",
  '''/* (a*b)%m：a,b 都到 1e18 时要用 unsigned long long 中转 */
unsigned long long r = ((unsigned long long)(a % m) * (b % m)) % m;''',
  "Python 直接 (a*b)%m；C 得先想清楚哪一步会溢出"),
]
VARIANTS["P5703"] = [
 ("a、b 到 10^100（高精度乘法）", "Python 直接乘；C 要手写高精度", "思路 1 的边界"),
 ("求 (a*b) % m", "Python (a*b)%m；C 用 unsigned long long / __int128", "思路 3"),
 ("累加 1..n 可能超 int", "先看 n 量级再选类型", "思路 2"),
]

SOLS["P5704"] = [
 ("库函数", "Python", "O(1)",
  '''print(input().strip().upper())''',
  "最短，43 字节就能过"),
 ("ASCII 加减", "Python", "O(1)",
  '''s = input().strip()
print(chr(ord(s) - 32))''',
  "a=97、A=65 差 32，这个规律写凯撒密码要用"),
 ("char 就是整数", "C", "O(1)",
  '''#include <stdio.h>
int main(){
    char c; scanf(" %c", &c);
    printf("%c\\n", c - 32);
    return 0;
}''',
  "C 里不用 ord/chr，char 直接参与算术"),
]
VARIANTS["P5704"] = [
 ("大写转小写", "upper() 改 lower()；C 里 c + 32", "三条都适用"),
 ("整句大小写互换", "逐字符 isupper 后 ±32", "思路 2"),
 ("凯撒密码 +k", "(ord(c)-97+k)%26+97，取模是关键", "思路 2"),
]

SOLS["P5705"] = [
 ("字符串切片", "Python", "O(n)",
  '''print(input().strip()[::-1])''',
  "4.321 是字符串，反转成 123.4，正好符合题意"),
 ("当整数反转（有坑）", "Python", "O(n)",
  '''s = input().strip()
a, b = s.split(".")
print(b[::-1] + "." + a[::-1])''',
  "按小数点切开各自反转，比转数值更稳；纯整数题才能用 %10 循环"),
 ("数组倒序输出", "C", "O(n)",
  '''#include <stdio.h>
#include <string.h>
int main(){
    char s[100]; scanf("%s", s);
    for (int i = (int)strlen(s) - 1; i >= 0; i--) putchar(s[i]);
    printf("\\n");
    return 0;
}''',
  "C 没有切片，只能先拿长度再倒着走"),
]
VARIANTS["P5705"] = [
 ("整数反转 123 变 321", "int 取模循环，不用字符串", "思路 2"),
 ("反转后去前导零 1200 变 21", "int 反转天然去掉；字符串要先 lstrip('0')", "思路 1 与 2 对比"),
 ("句子单词顺序反转", "Python ' '.join(s.split()[::-1])；C 双指针交换单词", "思路 1 与 3"),
]

SOLS["P5706"] = [
 ("f-string 格式化", "Python", "O(1)",
  '''t, n = map(float, input().split())
print(f"{t / n:.3f}")
print(int(n) * 2)''',
  ":.3f 自带四舍五入"),
 ("百分号格式化", "Python", "O(1)",
  '''t, n = map(float, input().split())
print("%.3f" % (t / n))
print(int(n) * 2)''',
  "老写法效果一样；别用 round() 代替格式化，它有银行家舍入"),
 ("printf 严格类型", "C", "O(1)",
  '''#include <stdio.h>
int main(){
    double t; int n;
    scanf("%lf%d", &t, &n);
    printf("%.3f\\n", t / n);
    printf("%d\\n", n * 2);
    return 0;
}''',
  "%lf 读 double、%.3f 输出；n 声明成 int 就不会打出 6.0"),
]
VARIANTS["P5706"] = [
 ("保留 k 位小数（k 由输入给）", 'f"{x:.{k}f}"；C 用 printf("%.*f", k, x)', "思路 1 与 3"),
 ("四舍五入到整数 vs 截断", "round() 与 int() 不同；C 用 +0.5 强转", "思路 2"),
 ("输出百分比 37.5%", "格式串里写 %% 转义", "思路 1 与 3"),
]

json.dump(SOLS, io.open("_sols_data.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(VARIANTS, io.open("_vars_data.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("数据已写:", len(SOLS), "题")