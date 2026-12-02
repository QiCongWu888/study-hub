/*  数字金字塔（for 版）
 *  编译：gcc 数字金字塔.c -o 数字金字塔
 *  运行：数字金字塔
 *
 *  思路只有三件事：
 *    1) 每行左边先留白：(n - i) 个"格子"
 *    2) 再升序打印 1..i
 *    3) 再降序打印 i-1..1
 *  第 i 行有 2*i-1 个数字，每行比上一行多两个格子，所以天然居中。
 */
#include <stdio.h>
#ifdef _WIN32
#include <windows.h>   /* 只为了 SetConsoleOutputCP，让控制台按 UTF-8 显示中文 */
#endif

int main(void)
{
#ifdef _WIN32
    SetConsoleOutputCP(65001);   /* 控制台改按 UTF-8 解释，中文提示不乱码 */
#endif
    int n, i, j, w, cw, t;

    printf("请输入层数 n (1~20): ");
    if (scanf("%d", &n) != 1 || n < 1 || n > 20) {
        printf("输入无效，请输入 1~20 的整数\n");
        return 1;
    }

    /* w = n 的位数（每个数字最少占几列） */
    w = 1;
    for (t = n; t >= 10; t /= 10)
        w++;

    /* cw = 每个"格子"占几列：一位数时就是 1 列，两位数以上额外留 1 列分隔 */
    cw = (w == 1) ? 1 : w + 1;

    for (i = 1; i <= n; i++) {
        /* 1) 左侧留白 */
        for (j = 1; j <= (n - i) * cw; j++)
            putchar(' ');

        /* 2) 升序 1..i */
        for (j = 1; j <= i; j++) {
            printf("%*d", w, j);
            if (w > 1) putchar(' ');
        }

        /* 3) 降序 i-1..1 */
        for (j = i - 1; j >= 1; j--) {
            printf("%*d", w, j);
            if (w > 1) putchar(' ');
        }

        putchar('\n');
    }
    return 0;
}
