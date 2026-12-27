"""
Program 18 — Find the Most Frequent Word in a String

Problem statement
Write a Python program to find the word that appears the maximum number of times in a sentence.

Example:
text = "python is easy and python is powerful"

Expected output:
Most Frequent Word: python
Frequency: 2

Test cases
Input	                Expected
apple banana apple	    apple — 2
hello hello hello	    hello — 3
a b a c b	            a — 2 (first maximum)
python is easy	        First word — 1
	                    No words found
cat dog cat dog bird    cat — 2 (first maximum)

Conditions
1. Use a dictionary.
2. Do not use Counter.
3. Do not use text.count() inside a loop.
4. If multiple words share the maximum frequency, return the one that appeared first.
5. Handle empty input.

Hint: First build the frequency dictionary. Then find the maximum frequency by traversing the dictionary.
"""

# text = "python is easy and python is powerful"
# text = "a b a c b"
# text = "cat dog cat dog bird"
text = ""

frequency = {}

for word in text.split():
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

max_value = None
max_key = None

for key, value in frequency.items():
    if max_value is None or value > max_value:
        max_value = value
        max_key = key

if max_key is not None:
    print(f"Most Frequent word: {max_key}")
    print(f"Frequency: {max_value}")
else:
    print("No words found")
