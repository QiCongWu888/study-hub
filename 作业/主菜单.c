/*  简易主菜单 + 子菜单（C 语言作业版）
 *  编译：gcc 主菜单.c -o 主菜单
 *  运行：主菜单
 *
 *  结构：
 *    主菜单 do-while { switch: 1→子菜单  2→金字塔  3→关于  0→退出  default→提示 }
 *    子菜单 do-while { switch: 1→求和  2→乘法表  3→素数  0→返回  default→提示 }
 *
 *  三个必须做到的点：
 *    1) 用 do-while，菜单至少显示一次，退出条件只认 0
 *    2) switch 一定要有 default，输入 9 这种要有明确提示
 *    3) scanf 失败（输入字母）要清空缓冲区，否则死循环
 */
#include <stdio.h>
#ifdef _WIN32
#include <windows.h>   /* 只为了 SetConsoleOutputCP，让控制台按 UTF-8 显示中文 */
#endif

/* 读一个整数：成功返回 1；输入非法返回 0；输入结束(EOF)返回 -1 */
static int read_int(int *v)
{
    if (scanf("%d", v) == 1) {
        return 1;
    }
    if (feof(stdin)) {                 /* 输入流结束，避免死循环 */
        return -1;
    }
    while (getchar() != '\n') {        /* 清掉这一行的垃圾字符 */
        if (feof(stdin)) return -1;
    }
    return 0;
}

/* ---------- 子菜单 ---------- */
static void sub_menu(void)
{
    int choice, n, i, j, s, is_prime;

    do {
        printf("\n  ---------- 计算工具 ----------\n");
        printf("    1. 求 1+2+...+n\n");
        printf("    2. 打印九九乘法表\n");
        printf("    3. 判断素数\n");
        printf("    0. 返回主菜单\n");
        printf("    请选择: ");

        if (read_int(&choice) != 1) {
            printf("    无效输入！\n");
            choice = -1;
            continue;
        }

        switch (choice) {
        case 1:
            printf("    n = ");
            if (read_int(&n) != 1 || n < 1) {
                printf("    n 必须是正整数\n");
                break;
            }
            s = 0;
            for (i = 1; i <= n; i++) s += i;
            printf("    1+2+...+%d = %d\n", n, s);
            break;

        case 2:
            for (i = 1; i <= 9; i++) {
                printf("    ");
                for (j = 1; j <= i; j++)
                    printf("%d*%d=%-2d ", j, i, i * j);
                printf("\n");
            }
            break;

        case 3:
            printf("    要判断的数: ");
            if (read_int(&n) != 1 || n < 2) {
                printf("    请输入 >= 2 的整数\n");
                break;
            }
            is_prime = 1;
            for (i = 2; i * i <= n; i++) {
                if (n % i == 0) { is_prime = 0; break; }
            }
            printf("    %d %s素数\n", n, is_prime ? "是" : "不是");
            break;

        case 0:
            printf("    返回主菜单\n");
            break;

        default:
            printf("    无效选择，请输入 0~3\n");
        }
    } while (choice != 0);
}

/* ---------- 打印数字金字塔 ---------- */
static void pyramid(void)
{
    int n, i, j;

    printf("    层数 n (1~9): ");
    if (read_int(&n) != 1 || n < 1 || n > 9) {
        printf("    请输入 1~9 的整数\n");
        return;
    }
    for (i = 1; i <= n; i++) {
        printf("    ");
        for (j = 1; j <= n - i; j++) putchar(' ');
        for (j = 1; j <= i; j++)     printf("%d", j);
        for (j = i - 1; j >= 1; j--) printf("%d", j);
        putchar('\n');
    }
}

int main(void)
{
#ifdef _WIN32
    SetConsoleOutputCP(65001);   /* 控制台改按 UTF-8 解释，中文提示不乱码 */
#endif
    int choice;

    printf("欢迎使用课程作业演示程序\n");

    do {
        printf("\n================ 主菜单 ================\n");
        printf("  1. 计算工具（子菜单）\n");
        printf("  2. 打印数字金字塔\n");
        printf("  3. 关于本程序\n");
        printf("  0. 退出\n");
        printf("请选择: ");

        if (read_int(&choice) != 1) {
            printf("无效输入，请重新选择\n");
            choice = -1;
            continue;
        }

        switch (choice) {
        case 1:
            sub_menu();
            break;
        case 2:
            pyramid();
            break;
        case 3:
            printf("  本程序演示 while / for 循环与 switch 分支，两层菜单嵌套。\n");
            break;
        case 0:
            printf("已退出，再见。\n");
            break;
        default:
            printf("无效选择，请输入 0~3\n");
        }
    } while (choice != 0);

    return 0;
}
