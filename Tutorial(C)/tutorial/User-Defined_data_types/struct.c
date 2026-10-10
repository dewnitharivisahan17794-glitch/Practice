#include <stdio.h>
#include <stdbool.h>
#include <string.h>

//struct = User - defined pack of data entry method.

typedef struct{char name[50]; int age; float gpa; bool Isfulltime;}Student;

void displaystudent(Student student);
int main()
{
    Student std1 = {"Dewnitha", 18, 3.4564, true };
    Student std2 = {"Saman", 20, 2.4536, false};
    Student std3 = {0};

    strcpy(std3.name, "Janaka");
    std3.age = 23;
    std3.gpa = 2.4354;
    std3.Isfulltime = true;

    displaystudent(std1);
    displaystudent(std2);
    displaystudent(std3);

    
}

void displaystudent(Student student)
    {
        printf("Name: %s\n", student.name);
        printf("Age: %d\n",student.age);
        printf("GPA: %.4f\n", student.gpa);
        printf("Full-Time: %s\n", (student.Isfulltime) ? "Yes": "No");
        printf("\n");
    }
