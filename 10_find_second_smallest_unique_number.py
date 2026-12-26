"""
Program 10 — Find the Second Smallest Unique Number Without Sorting

Problem statement
Write a Python program to find the second smallest unique number in a list without using sorting or built-in min().

Example:
numbers = [10, 5, 20, 3, 8, 3, 5]

Expected output:
Smallest: 3
Second Smallest: 5

Test cases
Input	              Expected
[10, 5, 20, 3, 8]	  5
[1, 1, 2, 2, 3]	      2
[5, 5, 5]	          No second smallest
[-10, -5, -30, 0]	  -10
[10, 20]	          20
[7]	                  No second smallest
[]	                  No second smallest

Conditions
1. Don't use sort(), sorted(), or min().
2. Find the answer in a single traversal.
3. Ignore duplicate values.
4. Handle negative numbers and empty lists.
5. Use O(1) extra space.

Hint: Think about maintaining two variables:
- smallest
- second_smallest

Be careful when:
- A new smallest value is found.
- A value is greater than the smallest but smaller than the second smallest.

- Duplicate values appear.
This problem is particularly useful for Python fresher coding assessments because 
it tests conditional logic, comparisons, duplicates, and edge cases together.
"""

numbers = [10, 5, 20, 3, 8, 3, 5]
# numbers = [1, 1, 2, 2, 3]
# numbers = [5, 5, 5]
# numbers = [-10, -5, -30, 0]
# numbers = [10, 20]
# numbers = [7]
# numbers = []

smallest = None
second_smallest = None

for no in numbers:

    if smallest is None or no < smallest:
        second_smallest = smallest
        smallest = no

    elif no > smallest:
        if second_smallest is None or no < second_smallest:
            second_smallest = no

if second_smallest is not None:
    print(f"Smallest: {smallest}")
    print(f"Second Smallest: {second_smallest}")

else:
    print("No second smallest")