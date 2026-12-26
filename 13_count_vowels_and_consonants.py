"""
Program 13 — Count Vowels and Consonants in a String

Problem statement
Write a Python program to count the number of vowels and consonants in a given string.

Example:
text = "Hello World"

Expected output:
Vowels: 3
Consonants: 7

Test cases
Input	          Vowels	Consonants
Hello World	       3	      7
Python	           1	      5
AEIOU	           5	      0
xyz	               0	      3
12345	           0	      0
""          	   0	      0
Suraj Gardi 123	   4	      6

Conditions
1. Use a loop.
2. Do not use regular expressions.
3. Count uppercase and lowercase vowels.
4. Ignore spaces, numbers and special characters.
5. Count only alphabetic consonants.

Hint:
You can use:
vowels = "aeiou"

Consider using lower() and isalpha().
"""

text = "Hello World 2134"

vowels = "aeiouAEIOU"

vowel_count = 0
consonant_count = 0

for ch in text:
    if ch in vowels:
        vowel_count += 1
    elif ch.isalpha():
        consonant_count += 1

print(f"Vowels: {vowel_count}")
print(f"Consonants: {consonant_count}")