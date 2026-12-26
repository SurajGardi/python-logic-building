"""
Program 11 — Rotate a List to the Right by K Positions

Problem statement
Write a Python program to rotate a list to the right by k positions.

Example:
numbers = [1, 2, 3, 4, 5]
k = 2

Expected output:
Rotated List: [4, 5, 1, 2, 3]

Test cases
Input	                Expected output
[1, 2, 3, 4, 5], k=2	[4, 5, 1, 2, 3]
[1, 2, 3, 4, 5], k=1	[5, 1, 2, 3, 4]
[1, 2, 3, 4, 5], k=5	[1, 2, 3, 4, 5]
[1, 2, 3, 4, 5], k=7	[4, 5, 1, 2, 3]
[10, 20, 30],    k=0	[10, 20, 30]
[1],             k=3	[1]
[],              k=2	[]

Conditions
1. Don't use a built-in rotation function.
2. Handle k greater than the list length.
3. Handle an empty list.
4. Bonus: perform the rotation in-place using O(1) extra space.

Hint: If the list has length n, rotating by k positions is equivalent to rotating by k % n.
"""

# Approach 1 : O(n)

numbers = [1, 2, 3, 4, 5]
k = 2

if numbers:
    k = k % len(numbers)

    rotated = numbers[-k:] + numbers[:-k]

    print("Rotated List:", rotated)
else:
    print("Rotated List:", numbers)


# Approach 2 : O(n × k)

# numbers = [1, 2, 3, 4, 5]
# k = 2

# if numbers:
#     k = k % len(numbers)

#     for i in range(k):
#         last = numbers.pop()
#         numbers.insert(0, last)

# print(numbers)