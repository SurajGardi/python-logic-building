"""
Program 15 — Find the First Repeating Character in a String

Write a Python program to find the first character that repeats while traversing the string from left to right.

Example:
text = "programming"

Expected output:
First Repeating Character: r

Test cases
Input	     Expected
programming	 r
hello	     l
banana	     a
abcdef	     No repeating character
aaaa	     a
""	         No repeating character
aabb	     a

Conditions
1. Use a set or dictionary.
2. Do not use text.count() inside a loop.
3. Return the first character that repeats during left-to-right traversal.
4. Handle empty strings and strings without repeats.
"""

# text = "programming"
text = "Hello"
# text = "abcdef"
# # text = "banana"
# # text = "abcdef"
# # text = "aaaa"
# text = ""


seen = set()
Found = False

for ch in text:
    if ch in seen:
        print(f"First Repeating Character: {ch}")
        Found = True
        break
    else:
        seen.add(ch)

if not Found:
    print("No repeating character")