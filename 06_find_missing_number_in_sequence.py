"""
Program 06 — Find the Missing Number in a Sequence

Problem: A list contains distinct numbers from 1 to n, but one number is missing. Find the missing number without sorting the list.

Example:
numbers = [1, 2, 4, 5, 6]
n = 6


Expected output:
Missing Number: 3


Test cases:
Input	Expected
[1, 2, 4, 5], n=5	3
[2, 3, 4, 5], n=5	1
[1, 2, 3, 4], n=5	5
[1], n=2	2
[2], n=2	1
Conditions
1. Don't use sorting.
2. Don't use set to solve it.
3. Try using a mathematical formula and a loop.
4. Assume exactly one number is missing and all others are distinct.
"""

numbers = [1, 2, 4, 5, 6]
n = 6

total_sum = 0

for no in numbers:
    total_sum = total_sum + no

expected_sum = n * (n + 1) // 2

missing_number = expected_sum - total_sum

print(f"Missing Number: {missing_number}")