# 1. WHAT IS A DICTIONARY?

# Dictionary stores data in KEY-VALUE pairs.
# Ordered (insertion order maintained).
# Mutable (can be modified).
# Keys must be unique and hashable.
# Values can be of any data type.
# Duplicate keys are not allowed.

student = {
    "name": "Ram",
    "age": 22,
    "marks": 85,
    "city": "Kathmandu"
}

print(student)
print(type(student))

# Empty dictionary
empty = {}

# Using dict()
empty = dict()


# 2. CREATING DICTIONARIES

# String keys
student = {"name": "Ram", "age": 22}

# Integer keys
numbers = {1: "One", 2: "Two", 3: "Three"}

# Mixed data types
data = {
    "name": "Ram",
    "age": 22,
    101: "Student",
    "active": True
}

# Duplicate keys (last value overwrites previous)
d = {"name": "Ram", "name": "Sita"}
print(d)

# Using dict constructor
student = dict(name="Ram", age=22, marks=85)
print(student)

# From list of tuples
data = dict([("name", "Ram"), ("age", 22)])
print(data)

# From two lists
keys = ["name", "age", "city"]
values = ["Ram", 22, "Kathmandu"]

data = dict(zip(keys, values))
print(data)

# Using fromkeys()
keys = ["name", "age", "city"]
data = dict.fromkeys(keys, None)
print(data)


# 3. ACCESSING DICTIONARY VALUES

student = {
    "name": "Ram",
    "age": 22,
    "marks": 85
}

# Access using key
print(student["name"])
print(student["age"])

# get() - Access safely
print(student.get("name"))
print(student.get("city"))

# Default value
print(student.get("city", "Not Available"))

# Difference:
# student["city"] -> KeyError if missing
# student.get("city") -> None if missing


# 4. ADDING NEW KEY-VALUE PAIRS

student = {"name": "Ram", "age": 22}

student["city"] = "Kathmandu"
student["marks"] = 85

print(student)


# 5. UPDATING DICTIONARY

student = {"name": "Ram", "age": 22}

# Update one value
student["age"] = 23

# Update multiple values
student.update({"city": "Kathmandu", "marks": 90})

print(student)

# Update using keyword arguments
student.update(country="Nepal")

print(student)


# 6. REMOVING ELEMENTS

student = {
    "name": "Ram",
    "age": 22,
    "marks": 85,
    "city": "Kathmandu"
}

# pop() - Remove specific key
student.pop("age")
print(student)

# popitem() - Remove last inserted pair
removed = student.popitem()
print(removed)

# del - Delete specific key
del student["marks"]

# clear() - Remove everything
student.clear()
print(student)


# 7. DICTIONARY METHODS

student = {
    "name": "Ram",
    "age": 22,
    "marks": 85
}

# keys() - Return all keys
print(student.keys())

# values() - Return all values
print(student.values())

# items() - Return key-value pairs
print(student.items())

# get() - Get value
print(student.get("name"))

# update() - Add or update values
student.update({"age": 23})

# pop() - Remove specific key
student.pop("age")

# popitem() - Remove last inserted pair
student.popitem()

# setdefault() - Return value or insert default
student.setdefault("city", "Kathmandu")

# copy() - Shallow copy
new_student = student.copy()

# fromkeys() - Create dictionary from keys
data = dict.fromkeys(["a", "b", "c"], 0)

# clear() - Remove all elements
data.clear()


# 8. ACCESSING ALL KEYS

student = {
    "name": "Ram",
    "age": 22,
    "marks": 85
}

for key in student.keys():
    print(key)


# 9. ACCESSING ALL VALUES

for value in student.values():
    print(value)


# 10. ACCESSING KEY AND VALUE TOGETHER

for key, value in student.items():
    print(key, value)


# 11. CHECKING KEY EXISTENCE

student = {"name": "Ram", "age": 22}

print("name" in student)
print("city" in student)

print("city" not in student)

# Important:
# in checks dictionary keys, not values.


# 12. DICTIONARY LENGTH

student = {"name": "Ram", "age": 22, "marks": 85}

print(len(student))


# 13. COPYING DICTIONARY

a = {"name": "Ram", "age": 22}

# Shallow copy
b = a.copy()

# Using dict()
c = dict(a)

# Assignment creates an alias
d = a

d["age"] = 30

print(a)
print(b)


# 14. NESTED DICTIONARY

students = {
    "student1": {
        "name": "Ram",
        "age": 22,
        "marks": 85
    },
    "student2": {
        "name": "Sita",
        "age": 23,
        "marks": 90
    }
}

print(students["student1"])
print(students["student1"]["name"])
print(students["student2"]["marks"])

# Modify nested value
students["student1"]["marks"] = 95

# Add nested value
students["student1"]["city"] = "Kathmandu"

print(students)


# 15. MODIFY NESTED DICTIONARY

employee = {
    "name": "Ram",
    "salary": 50000,
    "address": {
        "city": "Kathmandu",
        "country": "Nepal"
    }
}

employee["address"]["city"] = "Pokhara"

print(employee)


# 16. DICTIONARY COMPREHENSION

# Create squares
squares = {x: x**2 for x in range(1, 6)}
print(squares)

# Even numbers
evens = {
    x: x**2
    for x in range(1, 11)
    if x % 2 == 0
}
print(evens)

# Convert keys to uppercase
names = {"ram": 80, "sita": 90}

result = {
    key.upper(): value
    for key, value in names.items()
}

print(result)


# 17. CONDITIONAL DICTIONARY COMPREHENSION

marks = {
    "Ram": 85,
    "Sita": 35,
    "Hari": 75,
    "Gita": 90
}

passed = {
    name: score
    for name, score in marks.items()
    if score >= 40
}

print(passed)


# 18. DICTIONARY WITH IF-ELSE

numbers = [1, 2, 3, 4, 5]

result = {
    x: "Even" if x % 2 == 0 else "Odd"
    for x in numbers
}

print(result)


# 19. MERGING DICTIONARIES

a = {"name": "Ram", "age": 22}
b = {"city": "Kathmandu", "marks": 85}

# Using update()
result = a.copy()
result.update(b)
print(result)

# Using | operator (Python 3.9+)
result = a | b
print(result)

# Using unpacking
result = {**a, **b}
print(result)

# Duplicate keys are overwritten by the right side.


# 20. DICTIONARY UNPACKING

student = {"name": "Ram", "age": 22}

name, age = student

print(name)
print(age)

# Unpacking keys and values
for key, value in student.items():
    print(key, value)

# Unpacking dictionary into function arguments
def display(name, age):
    print(name, age)

display(**student)


# 21. SORTING DICTIONARY

marks = {
    "Ram": 85,
    "Sita": 95,
    "Hari": 70
}

# Sort by keys
print(dict(sorted(marks.items())))

# Sort by values
print(dict(sorted(marks.items(), key=lambda x: x[1])))

# Descending values
print(dict(sorted(
    marks.items(),
    key=lambda x: x[1],
    reverse=True
)))


# 22. MAXIMUM AND MINIMUM VALUES

marks = {
    "Ram": 85,
    "Sita": 95,
    "Hari": 70
}

print(max(marks.values()))
print(min(marks.values()))

# Name of student with highest marks
topper = max(marks, key=marks.get)
print(topper)

# Name of student with lowest marks
lowest = min(marks, key=marks.get)
print(lowest)


# 23. DICTIONARY WITH ZIP()

keys = ["name", "age", "city"]
values = ["Ram", 22, "Kathmandu"]

student = dict(zip(keys, values))

print(student)


# 24. DICTIONARY WITH ENUMERATE()

names = ["Ram", "Sita", "Hari"]

result = dict(enumerate(names))

print(result)


# 25. DICTIONARY WITH LIST

students = [
    {"name": "Ram", "marks": 85},
    {"name": "Sita", "marks": 90},
    {"name": "Hari", "marks": 75}
]

for student in students:
    print(student["name"], student["marks"])


# 26. LIST OF DICTIONARIES TO DATA

students = [
    {"name": "Ram", "age": 22},
    {"name": "Sita", "age": 23},
    {"name": "Hari", "age": 21}
]

names = [student["name"] for student in students]

ages = [student["age"] for student in students]

print(names)
print(ages)


# 27. DICTIONARY OF LISTS

data = {
    "names": ["Ram", "Sita", "Hari"],
    "ages": [22, 23, 21],
    "marks": [85, 90, 75]
}

print(data["names"])
print(data["marks"][0])


# 28. PRACTICAL: STUDENT MARKS ANALYSIS

students = {
    "Ram": 85,
    "Sita": 90,
    "Hari": 35,
    "Gita": 75
}

total = sum(students.values())
average = total / len(students)

print("Total:", total)
print("Average:", average)

for name, marks in students.items():

    if marks >= 40:
        print(name, "Passed")
    else:
        print(name, "Failed")


# 29. PRACTICAL: FREQUENCY COUNT

numbers = [1, 2, 2, 3, 3, 3, 4, 4]

frequency = {}

for num in numbers:
    frequency[num] = frequency.get(num, 0) + 1

print(frequency)


# 30. PRACTICAL: WORD FREQUENCY

sentence = "python is easy and python is powerful"

words = sentence.split()

frequency = {}

for word in words:
    frequency[word] = frequency.get(word, 0) + 1

print(frequency)


# 31. PRACTICAL: REMOVE DUPLICATE RECORDS

students = [
    {"id": 1, "name": "Ram"},
    {"id": 2, "name": "Sita"},
    {"id": 1, "name": "Ram"}
]

unique = {
    student["id"]: student
    for student in students
}

result = list(unique.values())

print(result)


# 32. PRACTICAL: GROUPING DATA

students = [
    {"name": "Ram", "department": "IT"},
    {"name": "Sita", "department": "HR"},
    {"name": "Hari", "department": "IT"},
    {"name": "Gita", "department": "HR"}
]

groups = {}

for student in students:

    department = student["department"]

    if department not in groups:
        groups[department] = []

    groups[department].append(student["name"])

print(groups)


# 33. PRACTICAL: BANK ACCOUNT

account = {
    "name": "Ram",
    "balance": 10000
}

# Deposit
deposit = 5000
account["balance"] += deposit

# Withdraw
withdraw = 2000

if withdraw <= account["balance"]:
    account["balance"] -= withdraw
else:
    print("Insufficient balance")

print(account)


# 34. PRACTICAL: PRODUCT INVENTORY

inventory = {
    "Laptop": {"price": 80000, "quantity": 5},
    "Mouse": {"price": 1000, "quantity": 20},
    "Keyboard": {"price": 2500, "quantity": 10}
}

for product, details in inventory.items():

    total_value = details["price"] * details["quantity"]

    print(product, total_value)


# 35. PRACTICAL: API JSON-LIKE DATA

user = {
    "id": 101,
    "name": "Ram",
    "email": "ram@example.com",
    "address": {
        "city": "Kathmandu",
        "country": "Nepal"
    },
    "skills": ["Python", "SQL", "Machine Learning"]
}

print(user["name"])
print(user["address"]["city"])
print(user["skills"][0])


# 36. JSON CONVERSION

import json

student = {
    "name": "Ram",
    "age": 22,
    "marks": 85
}

# Dictionary to JSON string
json_data = json.dumps(student, indent=4)
print(json_data)

# JSON string to dictionary
python_data = json.loads(json_data)
print(python_data)


# 37. DEFAULT DICTIONARY

from collections import defaultdict

# Automatically creates an empty list for missing keys
groups = defaultdict(list)

groups["IT"].append("Ram")
groups["IT"].append("Hari")
groups["HR"].append("Sita")

print(dict(groups))


# 38. COUNTER

from collections import Counter

numbers = [1, 2, 2, 3, 3, 3, 4, 4]

count = Counter(numbers)

print(count)
print(count.most_common(2))


# 39. DICTIONARY VIEW OBJECTS

student = {"name": "Ram", "age": 22}

keys = student.keys()
values = student.values()
items = student.items()

print(keys)
print(values)
print(items)

# Views reflect changes to the original dictionary.
student["city"] = "Kathmandu"

print(keys)


# 40. SHALLOW COPY VS DEEP COPY

import copy

original = {
    "name": "Ram",
    "marks": [80, 90]
}

# Shallow copy
shallow = original.copy()

# Deep copy
deep = copy.deepcopy(original)

original["marks"].append(100)

print("Original:", original)
print("Shallow:", shallow)
print("Deep:", deep)


# 41. ALL DICTIONARY METHODS QUICK REVISION

# clear()       - Remove all items
# copy()        - Shallow copy
# fromkeys()    - Create dictionary from keys
# get()         - Get value safely
# items()       - Get key-value pairs
# keys()        - Get all keys
# pop()         - Remove specific key
# popitem()     - Remove last inserted item
# setdefault()  - Get or insert default value
# update()      - Add or update items
# values()      - Get all values


# 42. IMPORTANT DICTIONARY OPERATIONS

# Access:          d["name"]
# Safe access:     d.get("name")
# Add:             d["city"] = "Kathmandu"
# Update:          d.update({"age": 25})
# Delete:          del d["age"]
# Membership:      "name" in d
# Length:          len(d)
# Keys:            d.keys()
# Values:          d.values()
# Items:           d.items()
# Merge:           d1 | d2
# Copy:            d.copy()
# Comprehension:   {k: v for k, v in data}


# 43. IMPORTANT DICTIONARY CONCEPTS

# Key-value pair
# Unique keys
# Mutable collection
# Insertion order
# Nested dictionary
# Dictionary comprehension
# Dictionary unpacking
# Shallow copy
# Deep copy
# Hashable keys
# JSON serialization
# defaultdict
# Counter






