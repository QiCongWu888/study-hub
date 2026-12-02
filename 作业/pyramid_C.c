/*  Variant C: row i prints 1..i  (right-angle triangle, like Luogu P5721)
 *  gcc pyramid_C.c -o pyramid_C.exe
 */
#include <stdio.h>

int main(void)
{
    int n, i, j, k;

    printf("n (1-9) = ");
    if (scanf("%d", &n) != 1 || n < 1 || n > 9) {
        printf("bad input\n");
        return 1;
    }

    k = 1;
    for (i = 1; i <= n; i++) {
        for (j = 1; j <= i; j++) {
            printf("%d", k);
            k++;
            if (j < i) putchar(' ');
        }
        putchar('\n');
    }
    return 0;
}
