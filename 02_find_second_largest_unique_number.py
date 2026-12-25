"""

Find the Second Largest Unique Number in a List Without Sorting


Problem statement:

Write a Python program to find the second-largest unique number in a list without 
using any sorting functions or methods.

Example input:
numbers = [10, 20, 5, 40, 30, 40, 20]


Expected output:
Second Largest Unique Number: 30


Additional test cases:
Input	                Expected output
[10, 20, 30, 40]	        30
[10, 10, 20, 20, 30]	    20
[5, 5, 5]	                No second-largest unique number
[-10, -20, -5, -30]	        -10
[100]	                    No second-largest unique number

Conditions:
1. Do not use sort() or sorted().
2. Do not use set() for the main solution.
3. Try to solve using a single traversal of the list.
4. Handle duplicate values and negative numbers.

"""

numbers = [10, 20, 5, 40, 30, 40, 20]

largest = None
second_largest = None

for no in numbers:

    if largest is None or no > largest:
        second_largest = largest
        largest = no

    elif no < largest:
        if second_largest is None or no > second_largest:
            second_largest = no

    # if largest is not None:           # written for debugging purpose inside the loop
    #     print(f" Largest Unique Number: {largest}")

    # if second_largest is not Noe:
    #     print(f"Second Largest Unique Number: {second_largest}")

if second_largest is not None:
    print(f"Second Largest Unique Number: {second_largest}")

else:
    print("No second-largest unique number")

    