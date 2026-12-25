#include <stdio.h>
#include <string.h>
int main()
{   int i,j=0;
    char ch[]="this is a string.";
    char c;
    puts(ch);
    printf("ÇëÊäÈëÒ»¸ö×Ö·û£º");
    c=getchar();
    for (i=0; ch[i]!='\0'; i++)
        if (ch[i]!=c)
            ch[j++]=ch[i];
    ch[j]='\0';
    printf("%s\n", ch);
    return 0;
}
