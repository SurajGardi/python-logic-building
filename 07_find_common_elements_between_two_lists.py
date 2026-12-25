"""
Program 07 — Find Common Elements Between Two Lists

Problem statement: Given two lists, find all elements that are present in both lists.

Example:
list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]


Expected output:
Common Elements: [30, 40, 50]


Test cases:
List 1	    List 2	    Expected
[1, 2, 3]	[2, 3, 4]	[2, 3]
[10, 20]	[30, 40]	[]
[1, 2, 3]	[1, 2, 3]	[1, 2, 3]
[5, 5, 10]	[5, 10, 10]	[5, 10]
[]	        [1, 2]	    []

Conditions:
1. Do not use set.intersection().
2. Preserve the order of elements from list1.
3. Do not include duplicate common elements in the result.
4. Try solving using a list and a set for efficient lookup.

Hint: Maintain a collection of already-added common elements so duplicates are not included.
"""

list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]

common_elements = []

# seen = set(list2)

# for no in list1:
#     if no in seen and no not in common_elements:
#         common_elements.append(no)

for no1 in list1:
    for no2 in list2:
        if no1 == no2:
            if no1 not in common_elements:
                common_elements.append(no1)

print(f"Common Elements: {common_elements}")
