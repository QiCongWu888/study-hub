/*  数字金字塔（while 版）——作业要求 while 的话交这一份
 *  编译：gcc 数字金字塔_while.c -o 数字金字塔_while
 *
 *  和 for 版逻辑完全一样，只是把三个循环都换成 while，
 *  计数器自己在外面维护，这是老师最想看到的"两种循环都能写"。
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

    w = 1;
    t = n;
    while (t >= 10) {          /* 求位数 */
        w++;
        t /= 10;
    }
    cw = (w == 1) ? 1 : w + 1;

    i = 1;
    while (i <= n) {
        j = 1;
        while (j <= (n - i) * cw) {      /* 左侧留白 */
            putchar(' ');
            j++;
        }
        j = 1;
        while (j <= i) {                 /* 升序 1..i */
            printf("%*d", w, j);
            if (w > 1) putchar(' ');
            j++;
        }
        j = i - 1;
        while (j >= 1) {                 /* 降序 i-1..1 */
            printf("%*d", w, j);
            if (w > 1) putchar(' ');
            j--;
        }
        putchar('\n');
        i++;
    }
    return 0;
}
