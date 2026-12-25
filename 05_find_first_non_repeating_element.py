"""
Program 05 — Find the First Non-Repeating Element in a List

Problem statement
Write a Python program to find the first element in a list that occurs exactly once.

If no such element exists, display an appropriate message.
Example input
numbers = [10, 20, 10, 30, 20, 40, 30, 50]

Expected output
First Non-Repeating Element: 40

Additional test cases
Input	           Expected output
[1, 2, 1, 3, 2]	   3
[5, 5, 4, 4, 3]	   3
[1, 1, 2, 2]	   No non-repeating element
[10, 20, 30]	   10
[]	               No non-repeating element
[0, -1, 0, 2, -1]  2

Conditions
1. Use a dictionary to count frequencies.
2. Preserve the original list order.
3. Do not use list.count().
4. Do not use collections.Counter.
5. Try solving using two traversals of the list.
"""

numbers = [10, 20, 10, 30, 20, 40, 30, 50]

frequency = {}

for no in numbers:
    if no in frequency:
        frequency[no] +=1
    else:
        frequency[no] = 1

found = False

for key, value in frequency.items():
    if value == 1:
        print(f"First Non-Repeating Element: {key}")
        found = True
        break

if found == False:
    print("No non-repeating element")
    