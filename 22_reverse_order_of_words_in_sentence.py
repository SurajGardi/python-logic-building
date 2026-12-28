"""
Program 22 — Reverse the Order of Words in a Sentence

Problem statement
Write a Python program to reverse the order of words in a sentence without reversing the individual words.

Example:
text = "Python is easy"

Expected output:
easy is Python

Test cases
Input	            Expected output
Python is easy	    easy is Python
hello world	        world hello
I love coding	    coding love I
Python	            Python
	                Empty string
one two three four	four three two one

Conditions
1. Use split() to separate words.
2. Reverse the order of words.
3. Do not reverse individual words.
4. Handle empty input.
5. Maintain a single space between words.

Hint: You can use a list and reverse its order, then combine the words using " ".join().
"""

text = "Python is easy"

words = text.split()
# print(words)
words.reverse()
# print(words)

rev_text = " ".join(words)

if rev_text:
    print(rev_text)
else:
    print("Empty string")
