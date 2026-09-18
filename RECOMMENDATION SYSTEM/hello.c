Objective: Write a program to implement text mining. #include <stdio.h>
#include <string.h>
#include <ctype.h>

int main()
{
    char text[1000];
    int i, characters = 0, words = 1, sentences = 0;
    int freq[26] = {0};

    printf("Enter a paragraph:\n");
    fgets(text, sizeof(text), stdin);

    for(i = 0; text[i] != '\0'; i++)
    {
        if(text[i] != '\n')
            characters++;

        if(text[i] == ' ' || text[i] == '\t')
            words++;

        if(text[i] == '.' || text[i] == '!' || text[i] == '?')
            sentences++;

        if(isalpha(text[i]))
        {
            char ch = tolower(text[i]);
            freq[ch - 'a']++;
        }
    }

    printf("\n------ Text Mining Report ------\n");
    printf("Total Characters : %d\n", characters);
    printf("Total Words      : %d\n", words);
    printf("Total Sentences  : %d\n", sentences);

    printf("\nLetter Frequency:\n");
    for(i = 0; i < 26; i++)
    {
        if(freq[i] > 0)
            printf("%c : %d\n", i + 'a', freq[i]);
    }

    return 0;
}

// Note: create a file input.txt file
// Input.txt
// I am a student of Amity University, Jaipur. I am learning data warehouse and data mining. My first program is text mining.

// Output

// Enter a paragraph:
// I am student of CSE department in Amity university rajasthan jaipur. i am satying in campus 

// ------ Text Mining Report ------
// Total Characters : 92
// Total Words      : 17
// Total Sentences  : 1

// Letter Frequency:
// a : 10
// c : 2
// d : 2
// e : 5
// f : 1
// g : 1
// h : 1
// i : 9
// j : 2
// m : 5
// n : 7
// o : 1
// p : 3
// r : 4
// s : 6
// t : 8
// u : 4
// v : 1
// y : 3