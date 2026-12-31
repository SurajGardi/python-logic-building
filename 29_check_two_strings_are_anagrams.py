"""
Program 29 — Check Whether Two Strings Are Anagrams

Problem: Write a Python program to check whether two strings are anagrams.

Anagrams contain the same characters with the same frequencies, but in a different order.

Example:
text1 = "listen"
text2 = "silent"

Expected output:
Strings are Anagrams

Test cases:
String 1	String 2	Expected
listen	    silent	    Anagrams
hello	    world	    Not Anagrams
aabb	    abab	    Anagrams
abc	        abcd	    Not Anagrams
race	    care	    Anagrams
a	        a	        Anagrams
""""""	    """"""	    Anagrams

Conditions
1. Use dictionaries to count character frequencies.
2. Do not use sorted().
3. Character frequency must match exactly.
4. Handle different string lengths.
5. Treat uppercase and lowercase as different.

Hint: Count each character's frequency in both strings, then compare the dictionaries.
"""

text1 = "listen"
text2 = "silent"

frequency1 = {}
frequency2 = {}

for ch in text1:
    if ch in frequency1:
        frequency1[ch] += 1
    else:
        frequency1[ch] = 1

for ch in text2:
    if ch in frequency2:
        frequency2[ch] += 1
    else:
        frequency2[ch] = 1

if frequency1.items() == frequency2.items():
    print("Strings are Anagrams")
else:
    print("Not Anagrams")

