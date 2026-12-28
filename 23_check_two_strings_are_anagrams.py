"""
Program 23 — Check Whether Two Strings Are Anagrams

Problem statement
Write a Python program to check whether two strings contain exactly the same characters with the same frequencies, but in a different order.

Example:
text1 = "listen"
text2 = "silent"

Expected output:
Strings are Anagrams

Test cases
String 1	String 2	Expected
listen	    silent	    Anagrams
hello	    world	    Not Anagrams
aabb	    abab	    Anagrams
abc	        abcd	    Not Anagrams
a	        a	        Anagrams
""""""	    """"""	    Anagrams
Listen	    silent	    Not Anagrams (case-sensitive)

Conditions
1. Do not use sorted().
2. Do not use collections.Counter.
3. Use a dictionary to count character frequencies.
4. Consider uppercase and lowercase different.
5. Handle empty strings.

Hint: Build a frequency dictionary for the first string, then traverse the second string and decrease the counts. Check whether all counts become zero.
"""

text1 = "listen"
text2 = "silent"
# text1 = "a"
# text2 = "a"
# text1 = """"""
# text2 = """"""

frequency1 = {}
frequency2 = {}

for ch1 in text1:
    if ch1 in frequency1:
        frequency1[ch1] += 1
    else:
        frequency1[ch1] = 1

for ch2 in text2:
    if ch2 in frequency2:
        frequency2[ch2] += 1
    else:
        frequency2[ch2] = 1

if frequency1.items() == frequency2.items():
    print("Strings are Anagrams")
else:
    print("Not Anagrams")


