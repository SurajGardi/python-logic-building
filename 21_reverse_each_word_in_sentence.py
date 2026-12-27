"""
Program 21 — Reverse Each Word in a Sentence

Problem statement
Write a Python program to reverse every individual word in a sentence while maintaining the original word order.

Example:
text = "Python is easy"

Expected output:
nohtyP si ysae

Test cases
Input	        Expected output
Python is easy	nohtyP si ysae
hello world	    olleh dlrow
I love coding	I evol gnidoc
Python	        nohtyP
	            Empty string
abc def ghi	    cba fed ihg

Conditions
1. Use split() to separate words.
2. Reverse each word individually.
3. Maintain the original order of words.
4. Do not reverse the entire sentence.
5. Handle empty input.

Hint: You can use slicing ([::-1]) to reverse an individual word. Store the reversed words and join them using " ".join().
"""

text = "Python is easy"

rev_text = ""


for word in text.split():
    rev_word = "".join(word[::-1])
    rev_text = rev_text +" "+ rev_word

if rev_text:
    print(rev_text)
else:
    print("Empty String")


# above code generated output has extra space before nohtyP
# soo we can solve this very cleanly using a list and join()

# text = "Python is easy"

# rev_words = []

# for word in text.split():
#     rev_word = word[::-1]
#     rev_words.append(rev_word)

# if rev_words:
#     rev_text = " ".join(rev_words)
#     print(rev_text)
# else:
#     print("Empty String")