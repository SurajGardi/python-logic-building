"""
Program 04 — Remove Duplicate Elements from a List While Preserving Order


Problem statement
Write a Python program to remove duplicate elements from a list while preserving the original order of elements.

Example input:
numbers = [10, 20, 10, 30, 20, 40, 30, 50]


Expected output:
Original List: [10, 20, 10, 30, 20, 40, 30, 50]
List After Removing Duplicates: [10, 20, 30, 40, 50]


Additional test cases
Input	             Expected output
[1, 1, 1, 2, 2, 3]	 [1, 2, 3]
[10, 20, 30]	     [10, 20, 30]
[]	                 []
[5, 4, 5, 3, 4, 2]	 [5, 4, 3, 2]
[-1, 0, -1, 2, 0]	 [-1, 0, 2]

Conditions
1. Use a for loop.
2. Preserve the original order.
3. Do not use list(set(numbers)).
4. Try solving without using any inbuilt duplicate-removal function.
5. Consider both approaches:
   - Using an additional list.
   - Using a set to track already-seen elements.
   
Concepts you will learn
- Membership operators (in, not in)
- Lists and sets
- Duplicate detection
- Maintaining insertion order
- Time and space complexity

"""

numbers = [10, 20, 10, 30, 20, 40, 30, 50]
# numbers = [1, 1, 1, 2, 2, 3]
# numbers = [10, 20, 30]
# numbers = [5, 4, 5, 3, 4, 2]
# numbers = [-1, 0, -1, 2, 0]


# Approch 1 list only = O(n²)
result = []

for no in numbers:
    if no not in result:
        result.append(no)

# --------

# Approach 2 List + set	= O(n)

result = []
seen = set()

for no in numbers:
    if no not in seen:
        result.append(no)
        seen.add(no)

# --------

print(f"Original List: {numbers}")
print(f"List After Removing Duplicates: {result}")
