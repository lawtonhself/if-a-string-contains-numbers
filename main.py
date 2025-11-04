# https://pynative.com/python-basic-exercise-for-beginners/
# Exercise 21: Check if a user-entered string contains any digits using a for loop
"""
Expected Output:

Enter a string: Pynative123Python
The string contains at least one digit.

Enter a string: PYnative
The string does not contain any digits.
"""


def count_numbers_in_string(str):
    """
    Checks a string for numbers and increments a counter with each digit in the sting
    """
    counter = 0
    for x in range(len(str)):
        if str[x].isnumeric():
            counter += 1
    return counter


USER_INPUT = input("Please enter a string:")
COUNT = count_numbers_in_string(USER_INPUT)
if COUNT == 0:
    print(f"{USER_INPUT} does not contain any digits.")
else:
    print(f"{USER_INPUT} contains at least one digit.")
