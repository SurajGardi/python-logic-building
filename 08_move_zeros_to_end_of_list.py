"""
Program 08 — Move All Zeros to the End of a List

Problem statement: Write a Python program to move all zeros to the end of a list while maintaining the relative order of non-zero elements.

Example:
numbers = [0, 1, 0, 3, 12]


Expected output:
Original List: [0, 1, 0, 3, 12]
Modified List: [1, 3, 12, 0, 0]


Test cases:
Input	Expected output
[0, 1, 0, 3, 12]	[1, 3, 12, 0, 0]
[1, 2, 3]	[1, 2, 3]
[0, 0, 0]	[0, 0, 0]
[1, 0, 2, 0, 3]	[1, 2, 3, 0, 0]
[]	[]
[0, -1, 0, 5, -3]	[-1, 5, -3, 0, 0]

Conditions:
1. Preserve the relative order of non-zero elements.
2. Do not use sorting.
3. Try solving with a single traversal.
4. Bonus: solve it without creating another list.

Hint: Think about separating non-zero elements from zeros.
"""

# Approach 1
numbers = [0, 1, 0, 3, 12]

position = 0

for no in numbers:
    if no != 0:
        numbers[position] = no
        position += 1

for i in range(position, len(numbers)):
    numbers[i] = 0

print(numbers)


# Approach 2
# numbers = [0, 1, 0, 3, 12]

# non_zero  = 0

# for i in range(len(numbers)):
    
#     if numbers[i] != 0:
#         numbers[i], numbers[non_zero] = numbers[non_zero], numbers[i]
#         non_zero += 1

# print(numbers)