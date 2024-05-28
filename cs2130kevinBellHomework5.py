# Kevin Bell
# Homework 5 - Recursion
# CS 2130
# Dr. Mark Huson
# File: cs2130kevinBellHomework5.py
# This program defines functions to recursively sum integers 
# within a given range and print a string in reverse, 
# allowing users to input ranges and strings 
# for the program to process interactively.

import sys

# Function to sum all the integers in the range between two integers recursively
def sum_range(val1, val2):
    # Basis: when the two values are equal, return one of them
    if val1 == val2:
        return val1
    # Ensure val1 is greater than val2
    if val1 < val2:
        val1, val2 = val2, val1
    # Recursive step: add val1 to the sum of the range from val1-1 to val2
    return val1 + sum_range(val1 - 1, val2)

# Function to print a string in reverse recursively
def print_rev_string(the_string, position):
    # Basis: if the position is within the bounds of the string
    if position < len(the_string):
        # Recursive step: call printRevString with the incremented position
        print_rev_string(the_string, position + 1)
        # Print the character at the current position
        print(the_string[position], end='')

# Main function
def main():
    while True:
        # Input range of integers
        print("Please enter your range of integers (on one or more lines) or 'q' to quit:")
        input_line1 = sys.stdin.readline().strip()
        if input_line1.lower() == 'q':
            break
        words = input_line1.split()
        if len(words) == 1:
            input_line2 = sys.stdin.readline().strip()
            if input_line2:
                val1, val2 = int(words[0]), int(input_line2)
            else:
                val1 = val2 = int(words[0])
        else:
            val1, val2 = map(int, words)

        # Calculate and print the sum of the integers in the range
        print(f"\nThe sum of all the integers from {val1} to {val2} is {sum_range(val1, val2)}\n")

        # Input a string
        print("Please enter a string or 'q' to quit:")
        the_string = input()
        if the_string.lower() == 'q':
            break

        # Reverse and print the string
        print("\nThe reverse of your input is:")
        print_rev_string(the_string, 0)
        print()

# Execute the main function
if __name__ == "__main__":
    main()