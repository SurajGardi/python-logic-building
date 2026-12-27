"""
Program 17 — Count the Frequency of Each Word in a String

Problem statement:

Write a Python program to count how many times each word appears in a sentence using a dictionary.

Example:
text = "python is easy and python is powerful"

Expected output:
python : 2
is : 2
easy : 1
and : 1
powerful : 1

Test cases:
Input	             Expected
apple banana apple	 apple:2, banana:1
hello hello hello	 hello:3
python is easy	     Each word:1
a b a c b	         a:2, b:2, c:1
	                 Empty dictionary
Python python	     Python:1, python:1

Conditions:
1. Use a dictionary.
2. Do not use collections.Counter.
3. Do not use text.count() inside a loop.
4. Preserve the order of first appearance.
5. Treat uppercase and lowercase as different words.
6. Ignore extra spaces between words.

Hint: Use split() to separate the sentence into words, then apply the same frequency-counting logic from Program 14.
"""

frequency = {}

text = "python is easy and python is powerful"


for word in text.split():
	if word in frequency:
		frequency[word] += 1
	else:
		frequency[word] = 1

for key, value in frequency.items():
	print(f"{key} : {value}")