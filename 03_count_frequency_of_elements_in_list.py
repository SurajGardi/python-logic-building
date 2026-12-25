"""
Program 03 — Count the Frequency of Each Element in a List

Problem statement
Write a Python program to count how many times each number occurs in a list using a dictionary.

Example input:
numbers = [10, 20, 10, 30, 20, 10, 40, 30, 20]

Expected output:
Element Frequency:
10 : 3
20 : 3
30 : 2
40 : 1

Conditions
1. Use a for loop.
2. Use a dictionary to store the frequency.
3. Do not use collections.Counter.
4. Do not use list.count().
5. Preserve the order in which each distinct number first appears.

Additional test cases

Input	           Expected frequency
[1, 1, 1, 1]	   1 : 4
[1, 2, 3, 4]	   Each occurs once
[5, 5, 2, 2, 5]	   5 : 3, 2 : 2
[]	               Empty frequency dictionary
[-1, 0, -1, 2]	   -1 : 2, 0 : 1, 2 : 1
Hint: Before incrementing a dictionary value, check whether the key already exists.

"""

numbers = [10, 20, 10, 30, 20, 10, 40, 30, 20]

frequency = {}

for no in numbers:
    if no in frequency:
        # frequency.setdefault(no,0)
        frequency[no] += 1
    else:
        frequency[no] = 1


print("Element Frequency:")
# print(frequency)
for key, value in frequency.items():
    print(f"{key} : {value}")