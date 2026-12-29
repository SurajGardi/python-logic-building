"""
Program 24 — Remove Duplicate Characters from a String

Problem statement
Write a Python program to remove duplicate characters from a string while preserving the order of their first appearance.

Example:
text = "programming"

Expected output:
After removing duplicates: progamin

Test cases
Input	    Expected
programming	progamin
banana	    ban
hello	    helo
aaaa	    a
abcdef	    abcdef
	        Empty string
aabbcc	    abc

Conditions
1. Do not use set() directly to generate the output.
2. Preserve the original character order.
3. Do not use text.count() inside a loop.
4. Handle empty strings.
5. You may use a set to track already-seen characters.

Hint: Create an empty set and an empty result string. Traverse the original string and add a character to the result only if it hasn't appeared before.
"""

text = "programming"
# text = "banana"
# text = "hello"
# text = "aaaa"
# text = "abcdef"
# text = ""
# text = "aabbcc"

if text == "":
    print("Empty String")
else:

    seen = set()
    result = ""

    for ch in text:
        if ch in seen:
            continue
        else:
            seen.add(ch)
            result += ch

    print(f"After removing duplicates: {result}")