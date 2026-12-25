"""
Program 09 — Find the Largest and Smallest Elements Without Built-in Functions

Problem statement
Write a Python program to find the minimum and maximum values in a list without using min(), max(), or sorting.

Example:
numbers = [10, 5, 30, 2, 45, 7]


Expected output:
Minimum: 2
Maximum: 45


Test cases:
Input	                Expected
[10, 5, 30, 2, 45, 7]	Min=2, Max=45
[1, 2, 3]	            Min=1, Max=3
[9]	                    Min=9, Max=9
[-10, -5, -30]	        Min=-30, Max=-5
[0, -1, 1]	            Min=-1, Max=1
[]	                    Handle empty list appropriately

Conditions
1. Don't use min(), max(), or sorted().
2. Use a single traversal.
3. Handle negative values.
4. Handle an empty list without raising an unexpected error.

Hint: Initialize both variables using the first element, then compare every remaining element.
"""

numbers = [10, 5, 30, 2, 45, 7]
# numbers = [1, 2, 3]
# numbers = [9]
# numbers = [-10, -5, -30]
# numbers = [0, -1, 1]
# numbers = []

maximum = None
minimum = None

for no in numbers:

    if maximum is None or no > maximum:
        maximum = no

    if minimum is None or no < minimum:
        minimum = no

if numbers:
    print(f"Minimum: {minimum}")
    print(f"Maximum: {maximum}")
else:
    print("List is empty")