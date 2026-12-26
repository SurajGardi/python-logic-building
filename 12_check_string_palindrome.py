"""
Program 12 — Check Whether a String Is a Palindrome

Problem statement
Write a Python program to check whether a given string is a palindrome.

A palindrome reads the same forward and backward.

Example:
text = "madam"

Expected output:
Palindrome

Test cases
Input	Expected output
madam	Palindrome
racecar	Palindrome
python	Not Palindrome
level	Palindrome
a	    Palindrome
""	    Palindrome
hello	Not Palindrome

Conditions
1. Don't use a built-in reverse function.
2. Try solving using a loop.
3. Compare characters from opposite ends.
4. Handle empty strings and single-character strings.

Bonus challenges:
- Solve using slicing ([::-1]).
- Solve using two pointers without creating another string.
- Later, extend it to ignore spaces and uppercase/lowercase differences.

Hint: Compare the first and last characters, then move toward the center.
"""

text = "madam"

# Approach 1 : using slicing ([::-1]). : O(n)

if text == text[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")

# Approach 2 : using two pointers without creating another string : O(n)

left = 0
right = len(text)-1

is_palindrome = True

while(left < right):
    if text[left] != text[right]:
        is_palindrome = False
        break

    right = right-1
    left = left+1

if is_palindrome:
    print("Palindrome")
else:
    print("Not Palindrome")


# Approach 3 : Building a reversed string : O(n²)

reversed_text = ""

for char in text:
    reversed_text = char + reversed_text

if text == reversed_text:
    print("Palindrome")
else:
    print("Not Palindrome")