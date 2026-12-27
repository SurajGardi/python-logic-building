"""
Program 19 — Find the Longest Word in a Sentence

Problem statement
Write a Python program to find the longest word in a sentence.

Example:
text = "Python programming is very interesting"

Expected output:
Longest Word: programming
Length: 11

Test cases
Input	                            Expected
Python programming is interesting	programming — 11
a bb ccc	                        ccc — 3
hello world	                        hello — 5 (first longest)
one	                                one — 3
	                                No words found
cat elephant dog	                elephant — 8

Conditions
1. Use split() to extract words.
2. Do not use max() to find the longest word.
3. If multiple words have the same length, return the first one.
4. Handle empty input.

Hint: Initialize the longest word to None, then traverse the list of words and update it only when a longer word is found.
"""

text = "Python programming is very interesting"

long_word = None
char_count = 0

for word in text.split():
    if len(word) > char_count:
        char_count = len(word)
        long_word = word

if long_word is not None:
    print(f"Longest Word: {long_word}")
    print(f"Length: {char_count}")
else:
    print("No words found")