#include <stdio.h>
#define N 10                 /* 最大阶数 + 1 */
int main()
{   int n,i,j,row,col,k, hf[N][N], p[N][N]={0};
    printf("输入魔方矩阵的阶数(3,5,7,9):");
    scanf("%d",&n);
    if (n%2==1)              /* n 为奇数 */
    {   i=1;  j=n/2+1;
        hf[1][n/2+1]=1;  p[1][n/2+1]=1;   /* 1 放第一行中间 */
        for (k=2; k<=n*n; k++)
        {   row=i-1;  col=j+1;            /* 右上 */
            if (row<1) row=n;
            if (col>n) col=1;             /* 回绕 */
            if (p[row][col]==1)           /* 已占，下移 */
            {   row=i+1;  col=j;
                if (row>n) row=1;
            }
            i=row;  j=col;
            hf[i][j]=k;  p[i][j]=1;
        }
        for (i=1; i<=n; i++)              /* 输出 */
        {   for (j=1; j<=n; j++) printf("%d\t", hf[i][j]);
            printf("\n");
        }
    }
    else printf("输入错误");
    return 0;
}
