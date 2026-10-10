// typedef is the reserved keyword that given existing datatype a "Nickname", 
//helps simplify complex types and improves code readability.

#include <stdio.h>


typedef int Num;
typedef char string[50];
typedef char Initals[3];

int main()
{
    Num x = 5;
    Num y = 8;
    Num z = x + y;

    printf("%d\n", z);
    Initals initals = "MG";
    string Name = "Dewnitha Rivisahan";
    string Hobby = "Badminton";
    printf("My name is %s %s. My hobby is Playing %s.",initals , Name , Hobby);



}