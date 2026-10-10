#include <stdio.h>

//enum = A user-defined data type that consists of the set of integer constants.


//enum days{SUNDAY, MONDAY, TUESDAY, WEDNESDAY, THURESDAY, FRIDAY, SATUREDAY, SUNDAY};
typedef enum{SUNDAY, MONDAY, TUESDAY, WEDNESDAY, THURESDAY, FRIDAY, SATUREDAY}Days;

int main()
{
    Days Weekend = SATUREDAY;

    if(Weekend == SATUREDAY || Weekend == SUNDAY)
    {
        printf("It's Weekend!");
    }

    else 
    {
        printf("It's Weekdays!");
    }
}