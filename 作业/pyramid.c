/*  Number pyramid - simplest safe version (ASCII only, no Chinese output)
 *  Build: gcc pyramid.c -o pyramid.exe
 *
 *  Only for n = 1..9, so every number takes exactly 1 column.
 *  Row i: print (n-i) spaces, then 1..i, then i-1..1.
 */
#include <stdio.h>

int main(void)
{
    int n, i, j;

    printf("n (1-9) = ");
    if (scanf("%d", &n) != 1 || n < 1 || n > 9) {
        printf("bad input: n must be 1..9\n");
        return 1;
    }

    for (i = 1; i <= n; i++) {
        for (j = 1; j <= n - i; j++) {
            putchar(' ');
        }
        for (j = 1; j <= i; j++) {
            printf("%d", j);
        }
        for (j = i - 1; j >= 1; j--) {
            printf("%d", j);
        }
        putchar('\n');
    }
    return 0;
}
