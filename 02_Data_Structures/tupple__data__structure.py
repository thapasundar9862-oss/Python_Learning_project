# 1. WHAT IS A TUPLE?

# Tuple is an ordered and immutable collection.
# Allows duplicate values.
# Supports indexing and slicing.
# Can store different data types.
# Once created, elements cannot be modified.

numbers = (10, 20, 30, 40, 50)
names = ("Ram", "Sita", "Hari")
mixed = (10, "Python", 3.5, True)

print(numbers)
print(type(numbers))

# Empty tuple
empty = ()

# Another way to create tuple
empty = tuple()


# 2. CREATING TUPLES

# Normal tuple
a = (1, 2, 3)

# Tuple without parentheses
b = 1, 2, 3

# Single element tuple (comma is necessary)
c = (10,)

# Not a tuple
d = (10)

print(type(a))
print(type(b))
print(type(c))
print(type(d))

# Using tuple() constructor
e = tuple([1, 2, 3])
print(e)


# 3. ACCESSING ELEMENTS (INDEXING)

numbers = (10, 20, 30, 40, 50)

# Positive indexing
print(numbers[0])
print(numbers[1])
print(numbers[2])

# Negative indexing
print(numbers[-1])
print(numbers[-2])
print(numbers[-3])


# 4. TUPLE SLICING

numbers = (10, 20, 30, 40, 50, 60)

# Start and stop
print(numbers[0:3])

# From beginning
print(numbers[:4])

# To end
print(numbers[2:])

# Full tuple
print(numbers[:])

# Step
print(numbers[::2])

# Reverse tuple
print(numbers[::-1])

# Negative slicing
print(numbers[-4:-1])


# 5. TUPLE IS IMMUTABLE

numbers = (10, 20, 30)

# Not allowed:
# numbers[0] = 100
# numbers.append(40)
# numbers.remove(20)

# But a tuple can contain mutable objects.
data = (10, [20, 30], 40)

data[1].append(50)

print(data)

# The list inside the tuple changed,
# but the tuple structure itself remains fixed.


# 6. TUPLE METHODS

numbers = (10, 20, 30, 20, 40, 20)

# count() - Count occurrences
print(numbers.count(20))

# index() - Find first position
print(numbers.index(30))

# index(value, start, stop)
print(numbers.index(20, 2))


# 7. BUILT-IN FUNCTIONS

numbers = (10, 20, 30, 40, 50)

print(len(numbers))       # Number of elements
print(max(numbers))       # Maximum
print(min(numbers))       # Minimum
print(sum(numbers))       # Total
print(sorted(numbers))    # Returns a list
print(any(numbers))       # Any truthy value?
print(all(numbers))       # All truthy values?


# 8. MEMBERSHIP OPERATORS

numbers = (10, 20, 30, 40)

print(20 in numbers)
print(50 not in numbers)


# 9. ITERATING THROUGH TUPLE

numbers = (10, 20, 30, 40)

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


# 10. TUPLE CONCATENATION

a = (1, 2, 3)
b = (4, 5, 6)

result = a + b

print(result)


# 11. TUPLE REPETITION

numbers = (1, 2)

print(numbers * 3)


# 12. TUPLE COMPARISON

a = (1, 2, 3)
b = (1, 2, 3)
c = (1, 2, 4)

print(a == b)
print(a == c)
print(a != c)

print((1, 2) < (1, 3))


# 13. TUPLE UNPACKING

student = ("Ram", 22, 85)

name, age, marks = student

print(name)
print(age)
print(marks)


# 14. EXTENDED UNPACKING

numbers = (1, 2, 3, 4, 5)

first, *middle, last = numbers

print(first)
print(middle)
print(last)


# 15. NESTED TUPLE

students = (
    ("Ram", 22, 80),
    ("Sita", 23, 90),
    ("Hari", 21, 75)
)

print(students[0])
print(students[0][0])
print(students[1][2])

# Iterate nested tuple
for student in students:
    for value in student:
        print(value)


# 16. TUPLE TO LIST

numbers = (10, 20, 30, 40)

my_list = list(numbers)

print(my_list)

# Modify list
my_list.append(50)

# Convert back to tuple
new_tuple = tuple(my_list)

print(new_tuple)


# 17. LIST TO TUPLE

numbers = [1, 2, 3, 4]

result = tuple(numbers)

print(result)


# 18. STRING TO TUPLE

name = "Python"

result = tuple(name)

print(result)


# 19. TUPLE TO SET

numbers = (1, 2, 2, 3, 3, 4)

result = set(numbers)

print(result)


# 20. TUPLE COMPREHENSION ALTERNATIVE

# Parentheses with comprehension create a generator,
# not a tuple.

result = (x**2 for x in range(1, 6))

print(type(result))

# Convert generator to tuple
result = tuple(x**2 for x in range(1, 6))

print(result)


# 21. TUPLE WITH ZIP()

names = ("Ram", "Sita", "Hari")
ages = (22, 23, 24)

result = tuple(zip(names, ages))

print(result)


# 22. TUPLE WITH ENUMERATE()

names = ("Ram", "Sita", "Hari")

result = tuple(enumerate(names))

print(result)


# 23. SORTING TUPLE

numbers = (50, 10, 40, 20, 30)

# Ascending
print(sorted(numbers))

# Descending
print(sorted(numbers, reverse=True))

# Sorted returns a list, not a tuple.
# Convert it back if required.
sorted_tuple = tuple(sorted(numbers))

print(sorted_tuple)


# 24. REVERSED TUPLE

numbers = (1, 2, 3, 4, 5)

result = tuple(reversed(numbers))

print(result)


# 25. TUPLE PACKING

# Packing multiple values into one tuple

student = "Ram", 22, 85

print(student)
print(type(student))


# 26. SWAPPING VARIABLES USING TUPLE

a = 10
b = 20

a, b = b, a

print(a)
print(b)


# 27. TUPLE AS DICTIONARY KEY

# Tuple can be used as a dictionary key
# if all its elements are hashable.

locations = {
    (27.7172, 85.3240): "Kathmandu",
    (28.2096, 83.9856): "Pokhara"
}

print(locations[(27.7172, 85.3240)])


# 28. TUPLE INSIDE DICTIONARY

student = {
    "name": "Ram",
    "marks": (80, 85, 90),
    "subjects": ("Math", "Science", "English")
}

print(student["marks"])
print(student["subjects"])


# 29. PRACTICAL: STUDENT MARKS ANALYSIS

marks = (80, 75, 90, 85, 70)

total = sum(marks)
average = total / len(marks)

print("Total:", total)
print("Average:", average)
print("Highest:", max(marks))
print("Lowest:", min(marks))


# 30. PRACTICAL: FIND SECOND LARGEST

numbers = (10, 50, 30, 90, 20, 90)

unique = sorted(set(numbers))

if len(unique) >= 2:
    print("Second largest:", unique[-2])
else:
    print("Not enough unique values")


# 31. PRACTICAL: FREQUENCY COUNT

numbers = (1, 2, 2, 3, 3, 3, 4, 4)

frequency = {}

for num in numbers:
    frequency[num] = frequency.get(num, 0) + 1

print(frequency)


# 32. PRACTICAL: FIND COMMON ELEMENTS

a = (1, 2, 3, 4)
b = (3, 4, 5, 6)

common = tuple(set(a) & set(b))

print(common)


# 33. PRACTICAL: DATABASE RECORD

# Tuples can represent fixed records.

employee = (101, "Ram", "Data Analyst", 50000)

employee_id, name, position, salary = employee

print("ID:", employee_id)
print("Name:", name)
print("Position:", position)
print("Salary:", salary)


# 34. PRACTICAL: COORDINATES

location = (27.7172, 85.3240)

latitude, longitude = location

print("Latitude:", latitude)
print("Longitude:", longitude)


# 35. PRACTICAL: MULTIPLE RETURN VALUES

def calculate(a, b):

    addition = a + b
    subtraction = a - b
    multiplication = a * b

    return addition, subtraction, multiplication


result = calculate(20, 10)

print(result)

add, sub, mul = calculate(20, 10)

print(add)
print(sub)
print(mul)


# 36. NAMED TUPLES (COLLECTIONS MODULE)

from collections import namedtuple

Student = namedtuple("Student", ["name", "age", "marks"])

s1 = Student("Ram", 22, 85)

print(s1.name)
print(s1.age)
print(s1.marks)

# Access using index
print(s1[0])

# Convert to dictionary
print(s1._asdict())

# Create a modified copy
s2 = s1._replace(marks=95)

print(s2)


# 37. TUPLE METHODS QUICK REVISION

# count() - Count occurrences
# index() - Find first index

# Tuple has only TWO built-in methods.


# 38. IMPORTANT BUILT-IN FUNCTIONS

# len()
# max()
# min()
# sum()
# sorted()
# any()
# all()
# tuple()
# list()
# set()
# enumerate()
# zip()
# reversed()
# iter()
# next()


# 39. IMPORTANT TUPLE CONCEPTS

# Ordered:
# Maintains insertion order.

# Immutable:
# Cannot directly add, remove or modify elements.

# Duplicates:
# Allows duplicate values.

# Indexing:
# Supports positive and negative indexing.

# Slicing:
# Supports slicing operations.

# Packing:
# Combining multiple values into a tuple.

# Unpacking:
# Assigning tuple elements to variables.

# Nested tuple:
# A tuple containing other tuples.

# Named tuple:
# Tuple-like structure with named fields.

# Hashable:
# A tuple containing only hashable elements
# can be used as a dictionary key or set element.



