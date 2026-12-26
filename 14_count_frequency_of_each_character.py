"""
Program 14 — Count the Frequency of Each Character in a String

Problem statement
Write a Python program to count how many times each character appears in a string using a dictionary.

Example:
text = "programming"

Expected output:
p : 1
r : 2
o : 1
g : 2
a : 1
m : 2
i : 1
n : 1


Test cases
Input	Expected
hello	h:1, e:1, l:2, o:1
banana	b:1, a:3, n:2
aaaa	a:4
Python	Every character:1
""	    Empty dictionary
a a	    a:2, space:1

Conditions
1. Use a dictionary.
2. Do not use collections.Counter.
3. Do not use text.count() inside a loop.
4. Preserve the order in which characters first appear.
5. Count spaces and punctuation as characters.

Hint: This is similar to your earlier list-frequency problem. Instead of using list elements as dictionary keys, use individual characters.
"""

text = "programming"
# text = "hello"
# text = "banana"
# text = "azaa"
# text = "Python"
# text = ""
# text = "a a"

frequency = {}

for ch in text:
    if ch in frequency:
        frequency[ch] += 1
    else:
        frequency[ch] = 1

for key, value in frequency.items():
    print(f"{key} : {value}")