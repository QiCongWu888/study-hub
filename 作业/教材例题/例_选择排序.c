#include <stdio.h>
int main()
{   int i,j,t,a[10],k;
    printf("请输入10个整数:");
    for (j=0; j<10; j++)
        scanf("%d", &a[j]);
    printf("\n");
    for (i=0; i<9; i++)
    {   k=i;                          /* 记下标 */
        for (j=i+1; j<10; j++)
            if (a[k]>a[j])
                k=j;
        if (i!=k)                     /* 本轮只交换一次 */
        {   t=a[k];  a[k]=a[i];  a[i]=t; }
    }
    printf("排序之后:\n");
    for (j=0; j<10; j++)
        printf("%4d", a[j]);
    printf("\n");
    return 0;
}
