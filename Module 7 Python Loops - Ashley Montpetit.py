# Program: Module 7 Python Loops
# Purpose: Loop through a list of 15 numbers and print whether each is odd or even.

# Create a list containing 15 numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]

# Loop through each number in the list
for number in numbers:
    # Check if the number is divisible by 2 with no remainder
    if (number % 2 == 0):
        print(str(number) + " is even")
    else:
        print(str(number) + " is odd")
