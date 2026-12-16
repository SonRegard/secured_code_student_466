#include <stdio.h>
int main(int argc, char **argv)
{
    if (argc < 2)
    {
        printf("need arg\n");
        return 1;
    }
    printf("%s", argv[1]); /* входът е данни, не формат */
    return 0;
}
