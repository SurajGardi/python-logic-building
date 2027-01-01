"""
Program 30 — Find the First Non-Repeating Word in a Sentence

Problem: Write a Python program to find the first word that appears exactly once in a sentence.

Example:
text = "apple banana apple mango banana orange"

Expected output:
First Non-Repeating Word: mango

Test cases:
Input	                            Expected
apple banana apple mango banana	    mango
hello world hello	                world
one two three	                    one
a a b b	                            No non-repeating word
python python	                    No non-repeating word
""""""	                            No non-repeating word

Conditions
1. Use split().
2. Use a dictionary to count word frequencies.
3. Preserve the original word order.
4. Do not use text.count() inside a loop.
5. Handle empty strings.

Hint: First count every word using a dictionary. Then traverse the original word list and return the first word whose frequency is 1.
"""

text = "apple banana apple mango banana orange"
# text = "hello world hello"
# text = "one two three"
# text = "a a b b"
# text = "python python"

frequency = {}

for word in text.split():
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

found = False

for key, value in frequency.items():
    if value == 1:
        found = True
        break
    else:
        found = False

if found:
    print(f"First Non-Repeating Word: {key}")
else:
    print("No Non-Repeating Word")