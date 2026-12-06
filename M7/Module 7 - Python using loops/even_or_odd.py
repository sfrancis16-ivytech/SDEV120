"""
Program:  even_or_odd.py
Author:   Steven Francis
Course:   SDEV120 - Module 7 Assignment, Python using loops
Purpose:  Stores a list of 15 numbers, uses a for loop to go through
          the list one number at a time, and prints whether each
          number is even or odd (for example "1 is odd", "2 is even").

Variables
    numbers  list that holds the 15 whole numbers to check
    number   loop variable; holds the current item from numbers on
             each pass through the for loop
"""

# numbers holds the 15 values the program will check
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]

# The for loop takes each item in numbers, in order, and stores it in
# number. The loop ends on its own after the last item in the list.
for number in numbers:
    # % gives the remainder after dividing by 2.
    # A remainder of 0 means the number divides evenly, so it is even.
    if (number % 2 == 0):
        # str(number) converts the number to a string so it can be
        # joined with the text in the same print statement
        print(str(number) + " is even")
    else:
        # any other remainder (1) means the number is odd
        print(str(number) + " is odd")
