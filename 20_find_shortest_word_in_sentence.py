"""
Program 20 — Find the Shortest Word in a Sentence

Problem statement
Write a Python program to find the shortest word in a sentence.

Example:
text = "Python programming is very interesting"

Expected output:
Shortest Word: is
Length: 2

Test cases
Input	                            Expected
Python programming is interesting	is — 2
a bb ccc	                        a — 1
hello world	                        hello — 5 (first shortest)
one	                                one — 3
	                                No words found
cat elephant dog	                cat — 3 (first shortest)

Conditions
1. Use split() to extract words.
2. Do not use min() to find the shortest word.
3. If multiple words have the same minimum length, return the first one.
4. Handle empty input.

Hint: This is almost the reverse of Program 19. Initialize the shortest word and its length, then update whenever you find a strictly shorter word.
"""

text = "Python programming is very interesting"

short_word = None
char_count = None

for word in text.split():
    if char_count is None or len(word) < char_count:
        char_count = len(word)
        short_word = word

if short_word is not None:
    print(f"Shortest Word: {short_word}")
    print(f"Length: {char_count}")
else:
    print("No words found")