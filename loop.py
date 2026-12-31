# 1. WHAT IS A LOOP?

# Loop is used to execute a block of code repeatedly.
# Python has two main loops:
# 1. for loop
# 2. while loop


# 2. FOR LOOP

# Iterate through a list
numbers = [10, 20, 30, 40]

for num in numbers:
    print(num)

# Iterate through a string
name = "Python"

for char in name:
    print(char)

# Iterate through a tuple
items = (1, 2, 3, 4)

for item in items:
    print(item)

# Iterate through a set
colors = {"Red", "Green", "Blue"}

for color in colors:
    print(color)

# Iterate through a dictionary
student = {"name": "Ram", "age": 22}

for key in student:
    print(key)

# Access dictionary keys and values
for key, value in student.items():
    print(key, value)


# 3. RANGE() FUNCTION

# range(stop)
for i in range(5):
    print(i)

# range(start, stop)
for i in range(1, 6):
    print(i)

# range(start, stop, step)
for i in range(1, 11, 2):
    print(i)

# Reverse range
for i in range(10, 0, -1):
    print(i)

# Even numbers
for i in range(2, 21, 2):
    print(i)

# Odd numbers
for i in range(1, 20, 2):
    print(i)


# 4. WHILE LOOP

# Executes while condition is True

i = 1

while i <= 5:
    print(i)
    i += 1

# Countdown
count = 5

while count > 0:
    print(count)
    count -= 1

# Sum of numbers
total = 0
i = 1

while i <= 10:
    total += i
    i += 1

print(total)


# 5. BREAK STATEMENT

# Stop the loop immediately

for i in range(1, 11):
    if i == 5:
        break
    print(i)


# 6. CONTINUE STATEMENT

# Skip current iteration

for i in range(1, 11):
    if i == 5:
        continue
    print(i)


# 7. PASS STATEMENT

# Empty placeholder statement

for i in range(5):
    pass

# Used when code will be written later


# 8. ELSE WITH FOR LOOP

# Else executes if loop finishes normally

for i in range(1, 6):
    print(i)
else:
    print("Loop completed")


# 9. ELSE WITH WHILE LOOP

i = 1

while i <= 5:
    print(i)
    i += 1
else:
    print("Completed")


# 10. NESTED LOOPS

# Loop inside another loop

for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)

# Multiplication table

for i in range(1, 6):
    for j in range(1, 11):
        print(i, "x", j, "=", i*j)


# 11. NESTED LOOPS - PATTERNS

# Square pattern

for i in range(5):
    for j in range(5):
        print("*", end=" ")
    print()

# Right triangle

for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()

# Inverted triangle

for i in range(5, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()

# Number pattern

for i in range(1, 6):
    for j in range(1, i+1):
        print(j, end=" ")
    print()


# 12. ENUMERATE()

# Get index and value together

names = ["Ram", "Sita", "Hari"]

for index, name in enumerate(names):
    print(index, name)

# Start indexing from 1

for index, name in enumerate(names, start=1):
    print(index, name)


# 13. ZIP()

# Iterate through multiple collections together

names = ["Ram", "Sita", "Hari"]
ages = [22, 23, 24]

for name, age in zip(names, ages):
    print(name, age)

# Three collections together

marks = [80, 90, 85]

for name, age, mark in zip(names, ages, marks):
    print(name, age, mark)


# 14. REVERSED()

numbers = [1, 2, 3, 4, 5]

for num in reversed(numbers):
    print(num)


# 15. SORTED() WITH LOOP

numbers = [5, 2, 8, 1, 3]

for num in sorted(numbers):
    print(num)

# Descending order
for num in sorted(numbers, reverse=True):
    print(num)


# 16. LOOP WITH CONDITIONAL STATEMENTS

numbers = [10, 15, 20, 25, 30]

for num in numbers:
    if num % 2 == 0:
        print(num, "Even")
    else:
        print(num, "Odd")


# 17. LIST COMPREHENSION

# Create a list using one line

squares = [x**2 for x in range(1, 6)]
print(squares)

# Even numbers
evens = [x for x in range(1, 21) if x % 2 == 0]
print(evens)

# Conditional expression
result = ["Even" if x % 2 == 0 else "Odd"
          for x in range(1, 11)]
print(result)


# 18. SET COMPREHENSION

unique_squares = {x**2 for x in range(1, 6)}
print(unique_squares)


# 19. DICTIONARY COMPREHENSION

squares = {x: x**2 for x in range(1, 6)}
print(squares)

# Conditional dictionary comprehension
even_squares = {
    x: x**2 for x in range(1, 11) if x % 2 == 0
}
print(even_squares)


# 20. GENERATOR EXPRESSION

# Generates values one by one

squares = (x**2 for x in range(1, 6))

for value in squares:
    print(value)


# 21. ITER() AND NEXT()

numbers = [10, 20, 30]

iterator = iter(numbers)

print(next(iterator))
print(next(iterator))
print(next(iterator))

# StopIteration occurs when no values remain.


# 22. ITERATING THROUGH NESTED LIST

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for row in matrix:
    for value in row:
        print(value, end=" ")
    print()


# 23. LOOP WITH DICTIONARY

student = {
    "name": "Ram",
    "age": 22,
    "marks": 85
}

# Keys
for key in student.keys():
    print(key)

# Values
for value in student.values():
    print(value)

# Key and value
for key, value in student.items():
    print(key, value)


# 24. PRACTICAL EXAMPLE: SUM AND AVERAGE

marks = [80, 75, 90, 85, 70]

total = 0

for mark in marks:
    total += mark

average = total / len(marks)

print("Total:", total)
print("Average:", average)


# 25. PRACTICAL EXAMPLE: FIND MAXIMUM

numbers = [10, 50, 30, 90, 20]

maximum = numbers[0]

for num in numbers:
    if num > maximum:
        maximum = num

print("Maximum:", maximum)


# 26. PRACTICAL EXAMPLE: COUNT FREQUENCY

numbers = [1, 2, 2, 3, 3, 3, 4, 4]

frequency = {}

for num in numbers:
    frequency[num] = frequency.get(num, 0) + 1

print(frequency)


# 27. PRACTICAL EXAMPLE: FACTORIAL

n = 5
factorial = 1

for i in range(1, n+1):
    factorial *= i

print(factorial)


# 28. PRACTICAL EXAMPLE: PRIME NUMBER

n = 17
is_prime = True

if n <= 1:
    is_prime = False
else:
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            is_prime = False
            break

print("Prime" if is_prime else "Not Prime")


# 29. PRACTICAL EXAMPLE: FIBONACCI SERIES

n = 10
a, b = 0, 1

for i in range(n):
    print(a, end=" ")
    a, b = b, a+b

print()


# 30. PRACTICAL EXAMPLE: SEARCH ELEMENT

numbers = [10, 20, 30, 40, 50]
target = 30

for num in numbers:
    if num == target:
        print("Found")
        break
else:
    print("Not Found")


# 31. PRACTICAL EXAMPLE: FILTER DATA

ages = [12, 18, 25, 15, 30, 16]

adults = []

for age in ages:
    if age >= 18:
        adults.append(age)

print(adults)


# 32. PRACTICAL EXAMPLE: PASSWORD ATTEMPTS

correct_password = "python123"
attempts = 3

while attempts > 0:
    password = input("Enter password: ")

    if password == correct_password:
        print("Login successful")
        break

    attempts -= 1
    print("Attempts remaining:", attempts)

else:
    print("Account locked")


# 33. PRACTICAL EXAMPLE: BANK MENU

balance = 10000

while True:

    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        print("Balance:", balance)

    elif choice == "2":
        amount = float(input("Deposit amount: "))
        if amount > 0:
            balance += amount
            print("Deposit successful")
        else:
            print("Invalid amount")

    elif choice == "3":
        amount = float(input("Withdraw amount: "))

        if 0 < amount <= balance:
            balance -= amount
            print("Withdrawal successful")
        else:
            print("Invalid amount or insufficient balance")

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice")


# 34. IMPORTANT LOOP KEYWORDS

# break    = Terminate loop
# continue = Skip current iteration
# pass     = Do nothing (placeholder)
# else     = Execute after normal loop completion


# 35. IMPORTANT BUILT-IN FUNCTIONS USED WITH LOOPS

# range()
# enumerate()
# zip()
# reversed()
# sorted()
# iter()
# next()
# len()
# sum()
# min()
# max()
# any()
# all()


# 36. LOOP CONTROL AND LOGIC SUMMARY

# for loop:
# Used when iterating over a sequence or iterable.

# while loop:
# Used when repetition depends on a condition.

# nested loop:
# Loop inside another loop.

# list comprehension:
# Create a list using an expression and iteration.

# generator expression:
# Generate values lazily, one at a time.

# enumerate():
# Access index and value together.

# zip():
# Iterate through multiple iterables together.

# ==========================================
# END OF PYTHON LOOPS NOTES
# ==========================================
