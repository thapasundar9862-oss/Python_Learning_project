# Display a message on the screen

print("Hello, World!")

# Display personal information

name = "Ram"
age = 22

print(name)
print(age)

name = input("Enter your name: ")

print("Welcome", name)

# Check the data type
print(type(name))

# Check the length
print(len(name))


# variable and data types
# Integer
age = 25

# Float
price = 99.50

# String
name = "Ram"

# Boolean
is_student = True

# None
result = None

print(type(age))
print(type(price))
print(type(name))
print(type(is_student))
print(type(result))

# type conversion
# Convert string to integer
age = int("25")

# Convert integer to float
price = float(100)

# Convert integer to string
number = str(100)

# Convert list to tuple
data = tuple([1, 2, 3])

print(age, price, number, data)

#arthmatic  operators
a = 20
b = 5

print(a + b)   # Addition
print(a - b)   # Subtraction
print(a * b)   # Multiplication
print(a / b)   # Division
print(a // b)  # Floor division
print(a % b)   # Modulus
print(a ** b)  # Exponentiation


# Comparison operators
a = 10
b = 20

print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)

# . Logical operators
age = 25
income = 50000

print(age >= 18 and income >= 30000)
print(age >= 18 or income >= 30000)
print(not age >= 18)

#  Assignment operators
x = 10

x += 5
x -= 2
x *= 2
x /= 2

print(x)


# Bitwise operators
a = 5  # Binary: 0101
b = 3  # Binary: 0011
print(a & b)  # Bitwise AND
print(a | b)  # Bitwise OR

# membership operators
languages = ["Python", "Java", "C++"]

print("Python" in languages)
print("PHP" not in languages)

# identity operators
a = [1, 2]
b = a
c = [1, 2]

print(a is b)
print(a is c)
print(a == c)
