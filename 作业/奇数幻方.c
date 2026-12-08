#include <stdio.h>

/* 奇数阶幻方 —— 罗伯法 (Siamese method)
 * 规则三条：
 *   1) 1 放在第一行正中
 *   2) 之后每个数放在上一个数的「右上」，越界就回绕（上行出界去最后一行，右列出界去第一列）
 *   3) 右上已被占，就放在上一个数的「正下方」
 */

int main(void)
{
    int n, k;
    int r, c, nr, nc;
    int p[11][11] = {0};   /* 下标 1..n，n 最大 9，多留一位防越界 */

    printf("n (1-9 odd): ");
    if (scanf("%d", &n) != 1) return 0;
    if (n < 1 || n > 9 || n % 2 == 0) {
        printf("only odd 1-9 supported\n");
        return 0;
    }

    r = 1;              /* 第一行 */
    c = n / 2 + 1;      /* 正中列（1 基） */
    p[r][c] = 1;

    for (k = 2; k <= n * n; k++) {   /* 注意是 <= ，否则最后一个数丢 */
        nr = r - 1;
        nc = c + 1;
        if (nr < 1) nr = n;         /* 上越界 → 最后一行 */
        if (nc > n) nc = 1;         /* 右越界 → 第一列 */

        if (p[nr][nc] != 0) {       /* 右上被占 → 放在当前位置正下方 */
            nr = r + 1;
            nc = c;
            if (nr > n) nr = 1;
        }

        p[nr][nc] = k;
        r = nr;                     /* 当前位置前移，这一句最容易漏 */
        c = nc;
    }

    for (r = 1; r <= n; r++) {
        for (c = 1; c <= n; c++) {
            printf("%4d", p[r][c]);
        }
        printf("\n");
    }
    return 0;
}
