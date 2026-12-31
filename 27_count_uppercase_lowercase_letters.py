"""
Program 27 — Count Uppercase and Lowercase Letters

Problem: Write a Python program to count uppercase and lowercase letters in a given string.

Example:
text = "Python Programming AI"

Expected output:
Uppercase Letters: 3
Lowercase Letters: 16

Test cases:
Input	        Uppercase	Lowercase
Python	            1	        5
HELLO	            5	        0
hello	            0	        5
PyThOn123	        3	        3
Hello World!	    2	        8
""""""	            0	        0

Conditions
1. Use a loop.
2. Use isupper() and islower().
3. Ignore digits, spaces and special characters.
4. Handle empty strings.

Hint: Initialize two counters and check each character.
"""

text = "Python Programming AI"

if text == "":
    print("Empty String")
else:
    
    uppercase = 0
    lowercase = 0

    for ch in text:
        if ch.isupper():
            uppercase += 1
        elif ch.islower():
            lowercase += 1

    print(f"Uppercase Letters: {uppercase}")
    print(f"Lowercase Letters: {lowercase}")