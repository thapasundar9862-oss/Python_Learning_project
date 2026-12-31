# What is a set?

# A set is an unordered collection of unique elements.

# When to use sets?
# - Removing duplicate values
# - Finding common elements
# - Finding differences
# - Membership testing


# 1. CREATING SET

s = {1, 2, 3, 4, 5}
empty_set = set()

# Duplicate values automatically removed
s = {1, 2, 2, 3, 3, 4}
print(s)

# String set
names = {"Ram", "Sita", "Hari"}

# Mixed data types
mixed = {1, "Python", 3.5, True}

# Type checking
print(type(s))


# 2. SET PROPERTIES

# Unordered
# Unique elements only
# Mutable
# No indexing or slicing
# No duplicate elements
# Set elements must be immutable/hashable


# 3. ADDING ELEMENTS

s = {1, 2, 3}

# Add single element
s.add(4)
print(s)

# Add multiple elements
s.update([5, 6, 7])
print(s)

# Update using another set
s.update({8, 9})
print(s)


# 4. REMOVING ELEMENTS

s = {10, 20, 30, 40, 50}

# Remove specific element (error if absent)
s.remove(20)

# Discard (no error if absent)
s.discard(100)

# Pop (remove arbitrary element)
removed = s.pop()
print(removed)

# Clear all elements
s.clear()
print(s)


# 5. COPYING SET

a = {1, 2, 3}
b = a.copy()

print(b)


# 6. SET MATHEMATICAL OPERATIONS

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

# UNION - Combine both sets
print(A.union(B))
print(A | B)

# INTERSECTION - Common elements
print(A.intersection(B))
print(A & B)

# DIFFERENCE - Elements in A but not B
print(A.difference(B))
print(A - B)

# SYMMETRIC DIFFERENCE - Non-common elements
print(A.symmetric_difference(B))
print(A ^ B)


# 7. UPDATE SET OPERATIONS

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

# Intersection update
A.intersection_update(B)
print(A)

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

# Difference update
A.difference_update(B)
print(A)

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

# Symmetric difference update
A.symmetric_difference_update(B)
print(A)


# 8. SET COMPARISON METHODS

A = {1, 2}
B = {1, 2, 3, 4}

# Check subset
print(A.issubset(B))

# Check superset
print(B.issuperset(A))

# Check disjoint (no common elements)
C = {5, 6, 7}
print(A.isdisjoint(C))


# 9. MEMBERSHIP OPERATORS

s = {10, 20, 30, 40}

print(20 in s)
print(50 not in s)


# 10. BUILT-IN FUNCTIONS

s = {10, 20, 30, 40, 50}

print(len(s))       # Number of elements
print(min(s))       # Minimum
print(max(s))       # Maximum
print(sum(s))       # Sum
print(sorted(s))    # Sorted list


# 11. LOOP THROUGH SET

s = {"Python", "Java", "C++"}

for item in s:
    print(item)


# 12. TYPE CONVERSION

# List to set (remove duplicates)
numbers = [1, 2, 2, 3, 3, 4]
unique = set(numbers)
print(unique)

# Tuple to set
t = (1, 2, 3, 3)
print(set(t))

# String to set (unique characters)
word = "programming"
print(set(word))

# Set to list
s = {1, 2, 3}
print(list(s))

# Set to tuple
print(tuple(s))


# 13. SET COMPREHENSION

# Create squares
squares = {x**2 for x in range(1, 6)}
print(squares)

# Even numbers
evens = {x for x in range(1, 11) if x % 2 == 0}
print(evens)

# Convert words to uppercase
words = {"python", "java", "sql"}
upper_words = {word.upper() for word in words}
print(upper_words)


# 14. FROZENSET (IMMUTABLE SET)

fs = frozenset([1, 2, 3, 4])

print(fs)

# Allowed operations
print(fs.union({5, 6}))
print(fs.intersection({2, 3}))
print(fs.difference({1, 2}))

# Not allowed
# fs.add(5)
# fs.remove(2)


# 15. REAL-WORLD EXAMPLE: STUDENT COURSES

python_students = {"Ram", "Sita", "Hari", "Gita"}
ml_students = {"Ram", "Hari", "Shyam", "Rita"}

# All students
all_students = python_students | ml_students

# Students studying both courses
both_courses = python_students & ml_students

# Only Python students
only_python = python_students - ml_students

# Students studying exactly one course
one_course = python_students ^ ml_students

print("All students:", all_students)
print("Both courses:", both_courses)
print("Only Python:", only_python)
print("One course only:", one_course)


# 16. PRACTICAL DATA CLEANING

# Remove duplicate records
data = [10, 20, 20, 30, 30, 40]
unique_data = list(set(data))
print(unique_data)

# Extract unique categories
categories = ["Male", "Female", "Male", "Female", "Other"]
unique_categories = set(categories)
print(unique_categories)

# Find missing categories between two datasets
dataset_1 = {"Age", "Gender", "Salary", "City"}
dataset_2 = {"Age", "Salary", "Department"}

print(dataset_1 - dataset_2)
print(dataset_2 - dataset_1)


# 17. ALL SET METHODS QUICK REVISION

# add()
# update()
# remove()
# discard()
# pop()
# clear()
# copy()
# union()
# intersection()
# difference()
# symmetric_difference()
# intersection_update()
# difference_update()
# symmetric_difference_update()
# issubset()
# issuperset()
# isdisjoint()

# END OF PYTHON SET NOTES
