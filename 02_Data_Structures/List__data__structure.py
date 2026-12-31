# 1. WHAT IS A LIST?

# List is an ordered, mutable collection.
# Allows duplicate values.
# Supports indexing and slicing.
# Can store multiple data types.

numbers = [10, 20, 30, 40, 50]
names = ["Ram", "Sita", "Hari"]
mixed = [10, "Python", 3.5, True]

print(numbers)
print(type(numbers))

# Empty list
empty = []


# 2. ACCESSING LIST ELEMENTS (INDEXING)

numbers = [10, 20, 30, 40, 50]

# Positive indexing
print(numbers[0])
print(numbers[1])
print(numbers[2])

# Negative indexing
print(numbers[-1])
print(numbers[-2])
print(numbers[-3])


# 3. LIST SLICING

numbers = [10, 20, 30, 40, 50, 60]

# list[start:stop]
print(numbers[0:3])

# From beginning
print(numbers[:4])

# To end
print(numbers[2:])

# Full list
print(numbers[:])

# Step
print(numbers[::2])

# Reverse list
print(numbers[::-1])

# Negative slicing
print(numbers[-4:-1])


# 4. MODIFYING LIST ELEMENTS

numbers = [10, 20, 30, 40]

numbers[0] = 100
print(numbers)

# Modify multiple elements
numbers[1:3] = [200, 300]
print(numbers)


# 5. ADDING ELEMENTS

numbers = [10, 20, 30]

# append() - Add one element at the end
numbers.append(40)
print(numbers)

# insert() - Add at specific index
numbers.insert(1, 15)
print(numbers)

# extend() - Add multiple elements
numbers.extend([50, 60, 70])
print(numbers)

# Concatenation
a = [1, 2, 3]
b = [4, 5, 6]

c = a + b
print(c)

# Repetition
print([1, 2] * 3)


# 6. REMOVING ELEMENTS

numbers = [10, 20, 30, 40, 50]

# remove() - Remove specified value
numbers.remove(20)
print(numbers)

# pop() - Remove by index (last by default)
removed = numbers.pop()
print(removed)
print(numbers)

# pop(index)
numbers.pop(0)
print(numbers)

# del - Delete by index
del numbers[0]

# Delete a slice
del numbers[0:2]

# clear() - Remove all elements
numbers.clear()
print(numbers)


# 7. SEARCHING ELEMENTS

numbers = [10, 20, 30, 20, 40]

# index() - Find first index
print(numbers.index(20))

# count() - Count occurrences
print(numbers.count(20))

# Membership
print(30 in numbers)
print(100 not in numbers)


# 8. SORTING LIST

numbers = [50, 10, 40, 20, 30]

# sort() - Ascending
numbers.sort()
print(numbers)

# Descending
numbers.sort(reverse=True)
print(numbers)

# sorted() - Returns a new sorted list
numbers = [50, 10, 40, 20, 30]

new_list = sorted(numbers)
print(new_list)
print(numbers)

# Sort strings
names = ["Ram", "Hari", "Sita"]
names.sort()
print(names)

# Sort by length
names.sort(key=len)
print(names)

# Sort using custom key
students = [
    {"name": "Ram", "marks": 80},
    {"name": "Sita", "marks": 95},
    {"name": "Hari", "marks": 70}
]

students.sort(key=lambda x: x["marks"], reverse=True)
print(students)


# 9. REVERSING LIST

numbers = [1, 2, 3, 4, 5]

# reverse() - Changes original list
numbers.reverse()
print(numbers)

# reversed() - Returns an iterator
print(list(reversed(numbers)))


# 10. COPYING LIST

a = [1, 2, 3]

# Shallow copy
b = a.copy()
print(b)

# Using slicing
c = a[:]
print(c)

# Using list()
d = list(a)
print(d)

# Assignment creates an alias, not a copy
e = a
e.append(4)

print(a)
print(e)


# 11. LIST BUILT-IN FUNCTIONS

numbers = [10, 20, 30, 40, 50]

print(len(numbers))       # Number of elements
print(max(numbers))       # Maximum
print(min(numbers))       # Minimum
print(sum(numbers))       # Total
print(sorted(numbers))    # Sorted list
print(any(numbers))       # Any truthy element?
print(all(numbers))       # All truthy elements?


# 12. ITERATING THROUGH LIST

numbers = [10, 20, 30, 40]

for num in numbers:
    print(num)

# Using range()
for i in range(len(numbers)):
    print(numbers[i])

# Using enumerate()
for index, value in enumerate(numbers):
    print(index, value)

# Start index from 1
for index, value in enumerate(numbers, start=1):
    print(index, value)


# 13. NESTED LIST

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matrix[0])
print(matrix[0][1])
print(matrix[1][2])

# Iterate nested list
for row in matrix:
    for value in row:
        print(value)


# 14. LIST COMPREHENSION

# Squares
squares = [x**2 for x in range(1, 6)]
print(squares)

# Even numbers
evens = [x for x in range(1, 21) if x % 2 == 0]
print(evens)

# Odd numbers
odds = [x for x in range(1, 21) if x % 2 != 0]
print(odds)

# If-else comprehension
result = [
    "Even" if x % 2 == 0 else "Odd"
    for x in range(1, 11)
]
print(result)

# Convert strings to uppercase
names = ["ram", "sita", "hari"]
upper_names = [name.upper() for name in names]
print(upper_names)


# 15. NESTED LIST COMPREHENSION

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

flattened = [value for row in matrix for value in row]
print(flattened)


# 16. FILTERING DATA

numbers = [10, 15, 20, 25, 30, 35]

filtered = [x for x in numbers if x >= 20]
print(filtered)

# Filter strings
names = ["Ram", "Sita", "Hari", "Rita"]

filtered_names = [name for name in names if name.startswith("R")]
print(filtered_names)


# 17. MAP() FUNCTION

numbers = [1, 2, 3, 4, 5]

squares = list(map(lambda x: x**2, numbers))
print(squares)

# Convert to uppercase
names = ["ram", "sita", "hari"]

upper_names = list(map(str.upper, names))
print(upper_names)


# 18. FILTER() FUNCTION

numbers = [1, 2, 3, 4, 5, 6, 7, 8]

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)


# 19. ZIP() WITH LIST

names = ["Ram", "Sita", "Hari"]
ages = [22, 23, 24]

combined = list(zip(names, ages))
print(combined)


# 20. UNPACKING LIST

numbers = [10, 20, 30]

a, b, c = numbers

print(a, b, c)

# Extended unpacking
numbers = [1, 2, 3, 4, 5]

first, *middle, last = numbers

print(first)
print(middle)
print(last)


# 21. LIST TO OTHER DATA TYPES

numbers = [1, 2, 2, 3, 3, 4]

# List to set
print(set(numbers))

# List to tuple
print(tuple(numbers))

# List to string
words = ["Python", "is", "powerful"]
print(" ".join(words))

# String to list
text = "Python"
print(list(text))


# 22. MULTIDIMENSIONAL LIST

data = [
    ["Ram", 22, 80],
    ["Sita", 23, 90],
    ["Hari", 21, 75]
]

for row in data:
    print("Name:", row[0])
    print("Age:", row[1])
    print("Marks:", row[2])


# 23. PRACTICAL: STUDENT MARKS ANALYSIS

marks = [80, 75, 90, 85, 70]

total = sum(marks)
average = total / len(marks)
highest = max(marks)
lowest = min(marks)

print("Total:", total)
print("Average:", average)
print("Highest:", highest)
print("Lowest:", lowest)


# 24. PRACTICAL: REMOVE DUPLICATES

numbers = [1, 2, 2, 3, 3, 4, 4, 5]

unique = list(dict.fromkeys(numbers))
print(unique)

# Preserves original order


# 25. PRACTICAL: FREQUENCY COUNT

numbers = [1, 2, 2, 3, 3, 3, 4, 4]

frequency = {}

for num in numbers:
    frequency[num] = frequency.get(num, 0) + 1

print(frequency)


# 26. PRACTICAL: FIND SECOND LARGEST

numbers = [10, 50, 30, 90, 20, 90]

unique = sorted(set(numbers))

if len(unique) >= 2:
    print("Second largest:", unique[-2])
else:
    print("Not enough unique values")


# 27. PRACTICAL: MERGE TWO LISTS

a = [1, 2, 3]
b = [4, 5, 6]

merged = a + b
print(merged)


# 28. PRACTICAL: COMMON ELEMENTS

a = [1, 2, 3, 4]
b = [3, 4, 5, 6]

common = list(set(a) & set(b))
print(common)


# 29. PRACTICAL: SEPARATE EVEN AND ODD

numbers = [1, 2, 3, 4, 5, 6, 7, 8]

even = []
odd = []

for num in numbers:

    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)

print("Even:", even)
print("Odd:", odd)


# 30. PRACTICAL: FLATTEN NESTED LIST

nested = [[1, 2], [3, 4], [5, 6]]

flat = []

for row in nested:
    for item in row:
        flat.append(item)

print(flat)


# 31. PRACTICAL: REVERSE LIST WITHOUT reverse()

numbers = [1, 2, 3, 4, 5]

reversed_list = []

for num in range(len(numbers)-1, -1, -1):
    reversed_list.append(numbers[num])

print(reversed_list)


# 32. PRACTICAL: SEARCH AN ELEMENT

numbers = [10, 20, 30, 40, 50]

target = 30

if target in numbers:
    print("Element found")
else:
    print("Element not found")


# 33. PRACTICAL: LIST OF STUDENTS AND GRADES

students = [
    {"name": "Ram", "marks": 85},
    {"name": "Sita", "marks": 95},
    {"name": "Hari", "marks": 35}
]

for student in students:

    if student["marks"] >= 40:
        print(student["name"], "Passed")
    else:
        print(student["name"], "Failed")


# 34. LIST METHODS QUICK REVISION

# append()  - Add one element
# extend()  - Add multiple elements
# insert()  - Insert at specific index
# remove()  - Remove specified value
# pop()     - Remove and return element
# clear()   - Remove all elements
# index()   - Find element position
# count()   - Count occurrences
# sort()    - Sort original list
# reverse() - Reverse original list
# copy()    - Create shallow copy


# 35. IMPORTANT OPERATIONS QUICK REVISION

# Indexing:       list[0]
# Negative index: list[-1]
# Slicing:        list[1:4]
# Concatenation:  list1 + list2
# Repetition:     list * 3
# Membership:     value in list
# Length:         len(list)
# Iteration:      for item in list
# Comprehension:  [x for x in list]
# Unpacking:      a, b, c = list


# 36. IMPORTANT LIST CONCEPTS

# Mutable:
# You can modify list elements.

# Ordered:
# Maintains insertion order.

# Duplicate:
# Allows duplicate elements.

# Indexing:
# Supports positive and negative indexing.

# Slicing:
# Extracts a portion of a list.

# Shallow copy:
# Creates a new outer list but nested objects
# may still be shared.

# List comprehension:
# Creates a new list using an expression.

# Nested list:
# A list containing other lists.


