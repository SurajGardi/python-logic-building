"""

Program 01: Classify Numbers into Even and Odd Lists

Problem statement
Write a Python program that accepts a list of integers and separates them into two different lists:
- One containing all even numbers.
- One containing all odd numbers.
Finally, display both lists.

Example input:
numbers = [10, 15, 22, 33, 40, 51, 64, 77]


Expected output:
Even Numbers: [10, 22, 40, 64]
Odd Numbers: [15, 33, 51, 77]

"""
numbers = [10, 15, 22, 33, 40, 51, 64, 77]

odd_numbers = []
even_numbers = []

for no in numbers:
    if no % 2 == 0:
        even_numbers.append(no)
    else:
        odd_numbers.append(no)

print(f"Even Numbers: {even_numbers}")
print(f"Odd Numbers: {odd_numbers}")

