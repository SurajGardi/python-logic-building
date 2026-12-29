"""
Program 25 — Check Whether a String Contains Only Unique Characters

Write a Python program to check whether every character in a string appears only once.

Example:
text = "Python"

Expected output:
All characters are unique

Test cases
Input	Expected
Python	All characters are unique
hello	Duplicate characters found
abcde	All characters are unique
aaaa	Duplicate characters found
aabb	Duplicate characters found
	    All characters are unique
a b	    All characters are unique

Conditions
1. Use a set.
2. Do not use text.count() inside a loop.
3. Treat uppercase and lowercase as different.
4. Spaces are considered characters.
5. Handle empty strings.

Hint: Traverse the string. If a character is already in the set, a duplicate exists. Otherwise, add it.
"""

text = "Python"
# text = "hello"
# text = "abcde"
# text = "aaaa"
# text = "aabb"
# text = "    "
# text = "a b"
# text =""


if text == "":
    print("Empty String")
else:

    seen = set()
    found = False

    for ch in text:
        if ch in seen:
            found = True
            break
        else:
            seen.add(ch)

    if found:
        print("Duplicate characters found")
    else:
        print("All characters are unique")