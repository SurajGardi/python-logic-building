"""
Program 26 — Count Letters, Digits and Special Characters

Problem: Write a Python program to count the number of letters, digits and special characters in a string.

Example:
text = "Python123@AI!"

Expected output:
Letters: 7
Digits: 3
Special Characters: 2

Test cases:
Input           Letters	Digits	Special
Python123@AI!	7	    3	    2
abc123	        3	    3	    0
Hello World!	10	    0	    2
12345	        0	    5	    0
@#$%	        0	    0	    4
""""""	        0	    0	    0

Conditions
1. Use a loop.
2. Use isalpha() and isdigit().
3. Spaces should not be counted as special characters.
4. Handle empty strings.

Hint: Use three counters and check each character separately.
"""

text = "Python123@AI!"

if text == "":
    print("Empty String")
else:
    
    letters = 0
    digits = 0
    special = 0

    for ch in text:
        if ch.isalpha():
            letters += 1
        elif ch.isdigit():
            digits += 1
        elif ch != " ":
            special += 1

    print(f"Letters: {letters}")
    print(f"Digits: {digits}")
    print(f"Special Characters: {special}")

