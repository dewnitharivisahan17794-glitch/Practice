#include <stdio.h>
#include <stdbool.h>

//ternary operators are shorthand of if-else statements.
// ternary operators == (Conditions) ? value of true : value of false

int main()
{
    int x = 16;
    int y = 9;

    int max = (x < y) ? y : x;
    printf("%d\n", max);
// within printf function it could be used.
    bool IsOnline = true;

    printf("%s\n", (IsOnline == true) ? "Online" : "Offline" );

}