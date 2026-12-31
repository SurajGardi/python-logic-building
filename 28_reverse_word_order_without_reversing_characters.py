"""
Program 28 — Reverse the Position of Each Word Without Reversing Characters

Problem: Write a Python program to reverse the order of words in a sentence while keeping each word's characters unchanged.

Example:
text = "Python is easy"

Expected output:
easy is Python

Test cases:
Input	        Expected output
Python is easy	easy is Python
Hello World	    World Hello
I love Python	Python love I
Python	        Python
""""""	        """"""
Hello World	    World Hello

Conditions
1. Use split().
2. Reverse the order of words.
3. Do not reverse individual characters.
4. Use " ".join() to create the final string.
5. Handle empty strings.

Hint: Split the sentence into words, reverse the list, and join them.
"""

text = "Python is easy"

words = text.split()

words = words[::-1]

result = " ".join(words)
