"""
Program 16 — Find the First Non-Repeating Character in a String

Problem: Find the first character that occurs exactly once in a string.

Example:
text = "swiss"

Expected output:
First Non-Repeating Character: w

Test cases:
Input	     Expected
swiss	     w
programming	 p
aabbc	     c
aabb	     No non-repeating character
abcdef	     a
a	         a
             No non-repeating character

Conditions:
1. Use a dictionary.
2. Do not use text.count() inside a loop.
3. Preserve original character order.
4. Handle empty strings.

This problem combines your Program 14 (frequency dictionary) with your Program 15 (left-to-right traversal).
"""

text = "swiss"
# text = "programming"
# text = "aabbc"
# text = "aabb"
# text = "abcdef"
# text = "a"
# text = ""

frequency = {}

for ch in text:
    if ch in frequency:
        frequency[ch] += 1
    else:
        frequency[ch] = 1

Found = False

for key, value in frequency.items():
    if value == 1:
        print(f"First Non-Repeating Character: {key}")
        Found = True
        break

if Found == False:
    print("No non-repeating character")