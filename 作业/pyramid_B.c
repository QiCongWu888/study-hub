/*  Variant B: every row repeats the same number (1 / 22 / 333 ...)
 *  gcc pyramid_B.c -o pyramid_B.exe
 */
#include <stdio.h>

int main(void)
{
    int n, i, j;

    printf("n (1-9) = ");
    if (scanf("%d", &n) != 1 || n < 1 || n > 9) {
        printf("bad input\n");
        return 1;
    }

    for (i = 1; i <= n; i++) {
        for (j = 1; j <= n - i; j++) putchar(' ');
        for (j = 1; j <= 2 * i - 1; j++) printf("%d", i);
        putchar('\n');
    }
    return 0;
}
