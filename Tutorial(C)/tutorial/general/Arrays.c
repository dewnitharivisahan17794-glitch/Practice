#include <stdio.h>

int main()
{
    int Numbers[] = {10, 20, 30, 40, 56};
    char Grades[] = {'A', 'B', 'C', 'D', 'F'};
    char Names[] = "Dewnitha";
    int score[5] = {0};

    printf("%d ", Numbers[0]);
    printf("%d ", Numbers[1]);
    printf("%d ", Numbers[2]);
    printf("%d ", Numbers[3]);
    printf("%d ", Numbers[4]);
    printf("\n");
    printf(" %c ", Grades[0]);
    printf(" %c ", Grades[1]);
    printf(" %c ", Grades[2]);
    printf(" %c ", Grades[3]);
    printf(" %c ", Grades[4]);
    printf(" %c ", Grades[5]);

    for(int i = 0; i < 8; i++)
    {
        printf("%c", Names[i]);
    }

    printf("\n");

    int Size = (sizeof(Names)/sizeof(Names[0])); //Get amount of characters in Names array.

    for(int i = 0; i < Size; i++)
    {
        printf("%c", Names[i]);
    }

    printf("\n");

    //Get User Input

    for (int i = 0; i < 5; i++)
    {
        printf("Enter Score: ");
        scanf("%d", &score[i]);
    }

    for (int i = 0; i < 5; i++)
    {
        printf("%d  ", score[i]);
    }

    printf("\n");
    printf("\n");
    
    //2D arrays

    int Num[][3] = {{10, 20, 30},   //[Rows][columns] #count of columns must be enterd.
                    {40, 50, 60},   // 10 is in 0 row and 0 columns[0][0]
                    {60, 70, 80}};
    
    for (int i=0; i < 3; i++) //Rows
    {
        for (int j = 0; j < 3; j++) //columns
        {
            printf("%d ", Num[i][j]);
        }
    
        printf("\n");
    }

    // Strings for Arrays

    char Games[3][10] = {"Football",    //[Amount of Names][Amount of Charaters in Name]
                         "Batminton",   //Games[0] = {'F', 'o', 'o', 't', 'b', 'a', 'l', 'l' ,'\0', '\0'}
                         "Hokkey"};
    
    printf("%s\n", Games[0]);
    printf("%s\n", Games[1]);
    printf("%s\n", Games[2]);

}