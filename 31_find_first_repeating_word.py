"""
Program 31 — Find the First Repeating Word in a Sentence

Problem: Write a Python program to find the first word that repeats while traversing a sentence from left to right.

Example:
text = "apple banana mango apple orange banana"

Expected output:
First Repeating Word: apple

Test cases:
Input	                    Expected
apple banana mango apple	apple
hello world hello	        hello
one two three	            No repeating word
a b c b a	                b
python python	            python
""""""	                    No repeating word

Conditions
1. Use split().
2. Use a set.
3. Find the first word whose occurrence is repeated while traversing left to right.
4. Do not use text.count() inside a loop.
5. Handle empty strings.

Hint: Traverse the words. If a word is already in the set, you have found the first repeating word. Otherwise, add it to the set.
"""

text = "apple banana mango apple orange banana"
# text = "hello world hello"
# text = "one two three"
# # text = "a a b b"
# # text = "python python"

seen = set()
found = False

for word in text.split():
    if word in seen:
        print(f"First Repeating Word: {word}")
        found = True
        break
    else:
        seen.add(word)

if not found:
    print("No repeating word")