"""
Program:  greater_than.py
Author:   Steven Francis
Course:   SDEV120 - Module 8 Assignment, Functions in Python
Purpose:  Defines a function named greater_than that compares two numbers
          and returns True when the first is greater than the second,
          otherwise False. The main section calls the function and prints
          the result as a full sentence.

Variables
    x, y     parameters of greater_than; the two numbers being compared
    a, b     the two numbers assigned in the main section
    result   stores the True or False value returned by greater_than
"""


# greater_than accepts two numbers, x and y, and returns True if x is
# greater than y. Any other case (x less than or equal to y) returns False.
def greater_than(x, y):
    if x > y:
        return True
    else:
        return False


# Main section
# Test scenario 2: a = 10 and b = 6 (scenario 1 used a = 2 and b = 3)
a = 10
b = 6

# Call the function and store the returned value in result
result = greater_than(a, b)

# str() converts a, b, and result to strings so they can be joined with the
# text in one print statement
print("The statement " + str(a) + " is greater than " + str(b) + " is " + str(result))
