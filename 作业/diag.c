/*  diag.c - diagnostic build, ASCII only.
 *  It shows exactly what the program received and where each row ends.
 *  gcc diag.c -o diag.exe
 */
#include <stdio.h>

int main(void)
{
    int n = -1;
    int ret;
    int i, j;

    printf("type n and press Enter: ");
    fflush(stdout);

    ret = scanf("%d", &n);
    printf("\n[diag] scanf returned %d, n = %d\n", ret, n);

    if (ret != 1) {
        printf("[diag] input was NOT a plain ascii integer.\n");
        printf("[diag] maybe full-width digit, or a space/letter before it.\n");
        return 1;
    }
    if (n < 1 || n > 9) {
        printf("[diag] n out of range 1..9\n");
        return 1;
    }

    printf("[diag] rows below are wrapped in | :\n");
    for (i = 1; i <= n; i++) {
        putchar('|');
        for (j = 1; j <= n - i; j++) putchar(' ');
        for (j = 1; j <= i; j++) printf("%d", j);
        for (j = i - 1; j >= 1; j--) printf("%d", j);
        printf("|\n");
    }
    return 0;
}
