# 1. WHAT IS A FUNCTION?

# A function is a reusable block of code.
# It performs a specific task.
# We define a function using the def keyword.

def greet():
    print("Hello, Welcome to Python!")

# Function calling
greet()
greet()


# 2. FUNCTION WITH PARAMETERS

# Parameters receive values from the caller.

def greet(name):
    print("Hello", name)

greet("Ram")
greet("Sita")


# 3. FUNCTION WITH MULTIPLE PARAMETERS

def student(name, age, course):
    print("Name:", name)
    print("Age:", age)
    print("Course:", course)

student("Ram", 22, "Python")


# 4. ARGUMENTS VS PARAMETERS

# Parameters: Variables defined in function definition.
# Arguments: Actual values passed during function calling.

def add(a, b):  # a and b are parameters
    print(a + b)

add(10, 20)     # 10 and 20 are arguments


# 5. POSITIONAL ARGUMENTS

def information(name, age):
    print(name, age)

information("Ram", 22)


# 6. KEYWORD ARGUMENTS

def information(name, age):
    print("Name:", name)
    print("Age:", age)

information(age=22, name="Ram")


# 7. DEFAULT ARGUMENTS

# Default value is used when no argument is supplied.

def greet(name="Guest"):
    print("Hello", name)

greet()
greet("Ram")


# 8. MULTIPLE DEFAULT PARAMETERS

def employee(name, department="IT", salary=30000):
    print(name, department, salary)

employee("Ram")
employee("Sita", "Finance")
employee("Hari", "HR", 50000)


# 9. RETURN STATEMENT

# return sends a result back to the caller.
# print() only displays a value.

def add(a, b):
    return a + b

result = add(10, 20)

print(result)

# Use returned values in further calculations
total = add(10, 20) + 50
print(total)


# 10. DIFFERENCE BETWEEN PRINT AND RETURN

def example_print():
    print(100)

def example_return():
    return 100

a = example_print()
b = example_return()

print("Print function result:", a)
print("Return function result:", b)

# print() displays a value but returns None.
# return gives a value back to the caller.


# 11. RETURN MULTIPLE VALUES

def calculate(a, b):
    addition = a + b
    subtraction = a - b
    multiplication = a * b

    return addition, subtraction, multiplication

result = calculate(20, 10)

print(result)

# Unpacking returned values
add_result, sub_result, mul_result = calculate(20, 10)

print(add_result)
print(sub_result)
print(mul_result)


# 12. VARIABLE LENGTH ARGUMENTS (*args)

# *args allows multiple positional arguments.
# It collects them into a tuple.

def total(*args):
    print(args)
    print(type(args))
    return sum(args)

print(total(10, 20, 30))
print(total(10, 20, 30, 40, 50))


# 13. USING *args WITH LOOP

def student_marks(*marks):

    for mark in marks:
        print(mark)

student_marks(80, 90, 75, 85)


# 14. VARIABLE KEYWORD ARGUMENTS (**kwargs)

# **kwargs collects keyword arguments into a dictionary.

def information(**kwargs):

    print(kwargs)

    for key, value in kwargs.items():
        print(key, ":", value)

information(
    name="Ram",
    age=22,
    course="Python",
    country="Nepal"
)


# 15. COMBINE NORMAL PARAMETERS, *args AND **kwargs

def profile(name, *skills, **details):

    print("Name:", name)
    print("Skills:", skills)
    print("Details:", details)

profile(
    "Ram",
    "Python",
    "SQL",
    "Machine Learning",
    age=22,
    country="Nepal"
)


# 16. ARGUMENT UNPACKING

# * unpacks a list or tuple into positional arguments.

def add(a, b, c):
    return a + b + c

numbers = [10, 20, 30]

print(add(*numbers))


# ** unpacks a dictionary into keyword arguments.

def student(name, age):
    print(name, age)

data = {"name": "Ram", "age": 22}

student(**data)


# 17. LOCAL VARIABLES

# Variables created inside a function are local.

def example():
    x = 100
    print(x)

example()

# print(x)  # NameError: x is local to example()


# 18. GLOBAL VARIABLES

# Global variables are defined outside functions.

x = 100

def display():
    print(x)

display()


# 19. GLOBAL KEYWORD

x = 10

def update():
    global x
    x = 50

update()

print(x)


# 20. NONLOCAL KEYWORD

# nonlocal modifies a variable in an enclosing function.

def outer():

    x = 10

    def inner():
        nonlocal x
        x = 50

    inner()
    print(x)

outer()


# 21. VARIABLE SCOPE - LEGB RULE

# L = Local
# E = Enclosing
# G = Global
# B = Built-in

x = "Global"

def outer():

    x = "Enclosing"

    def inner():
        x = "Local"
        print(x)

    inner()

outer()


# 22. LAMBDA FUNCTION

# Lambda is a small anonymous function.
# It contains a single expression.

add = lambda a, b: a + b

print(add(10, 20))

square = lambda x: x ** 2

print(square(5))


# 23. LAMBDA WITH CONDITIONAL

check = lambda x: "Even" if x % 2 == 0 else "Odd"

print(check(10))
print(check(7))


# 24. HIGHER ORDER FUNCTIONS

# A function that takes another function as an argument
# or returns another function is a higher-order function.

def calculate(func, a, b):
    return func(a, b)

def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

print(calculate(add, 10, 20))
print(calculate(multiply, 10, 20))


# 25. FUNCTION RETURNING ANOTHER FUNCTION

def outer():
    
    def inner():
        print("Inner function")

    return inner

result = outer()
result()


# 26. MAP FUNCTION

# map() applies a function to every item.

numbers = [1, 2, 3, 4, 5]

result = map(lambda x: x * 2, numbers)

print(list(result))


# 27. FILTER FUNCTION

# filter() selects items based on a condition.

numbers = [1, 2, 3, 4, 5, 6]

result = filter(lambda x: x % 2 == 0, numbers)

print(list(result))


# 28. REDUCE FUNCTION

# reduce() combines elements into one result.

from functools import reduce

numbers = [1, 2, 3, 4, 5]

result = reduce(lambda a, b: a + b, numbers)

print(result)


# 29. RECURSION

# A function calling itself is called recursion.
# Every recursive function needs a base case.

def countdown(n):

    if n <= 0:
        return

    print(n)

    countdown(n - 1)

countdown(5)


# 30. FACTORIAL USING RECURSION

def factorial(n):

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)

print(factorial(5))


# 31. FIBONACCI USING RECURSION

def fibonacci(n):

    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)

for i in range(7):
    print(fibonacci(i))


# 32. ITERATIVE VS RECURSIVE

# Iterative factorial

def factorial_loop(n):

    result = 1

    for i in range(1, n + 1):
        result *= i

    return result

print(factorial_loop(5))


# 33. GENERATOR FUNCTION

# Generator functions use yield.
# They produce values one at a time.
# They do not need to store all generated values in memory.

def numbers():

    yield 1
    yield 2
    yield 3

result = numbers()

print(next(result))
print(next(result))
print(next(result))


# 34. GENERATOR WITH LOOP

def count_up_to(n):

    for i in range(1, n + 1):
        yield i

for number in count_up_to(5):
    print(number)


# 35. GENERATOR EXPRESSION

numbers = (x * x for x in range(5))

for number in numbers:
    print(number)


# 36. DECORATORS

# A decorator modifies or extends a function's behavior.
# It takes a function and returns a function.

def my_decorator(func):

    def wrapper():
        print("Before function")

        func()

        print("After function")

    return wrapper


@my_decorator
def greet():
    print("Hello Python")

greet()


# 37. DECORATOR WITH ARGUMENTS

def my_decorator(func):

    def wrapper(*args, **kwargs):

        print("Function started")

        result = func(*args, **kwargs)

        print("Function completed")

        return result

    return wrapper


@my_decorator
def add(a, b):
    return a + b

print(add(10, 20))


# 38. FUNCTOOLS WRAPS

# wraps preserves the original function's metadata.

from functools import wraps

def decorator(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper


# 39. DOCSTRINGS

# Docstrings explain what a function does.

def add(a, b):
    """
    This function adds two numbers.
    Parameters: a, b
    Returns: Sum of two numbers.
    """
    return a + b

print(add.__doc__)
help(add)


# 40. TYPE HINTS / ANNOTATIONS

# Type hints describe expected input and output types.
# Python does not automatically enforce these types.

def add(a: int, b: int) -> int:
    return a + b

print(add(10, 20))


# 41. FUNCTION AS A VARIABLE

def greet():
    return "Hello Python"

message = greet

print(message())


# 42. CLOSURES

# A closure remembers variables from its enclosing scope.

def multiplier(n):

    def calculate(x):
        return x * n

    return calculate

double = multiplier(2)
triple = multiplier(3)

print(double(10))
print(triple(10))


# 43. FUNCTION COMPOSITION

def double(x):
    return x * 2

def add_ten(x):
    return x + 10

result = add_ten(double(5))

print(result)


# 44. PARTIAL FUNCTIONS

# partial() creates a new function with some arguments fixed.

from functools import partial

def power(base, exponent):
    return base ** exponent

square = partial(power, exponent=2)

print(square(5))


# 45. FUNCTION CACHING

# lru_cache stores previous function results.
# It can improve repeated calculations.

from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci(n):

    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(10))


# 46. FUNCTION WITH EXCEPTION HANDLING

def divide(a, b):

    try:
        return a / b

    except ZeroDivisionError:
        return "Cannot divide by zero"

print(divide(10, 2))
print(divide(10, 0))


# 47. FUNCTION WITH INPUT

def calculate_square():

    number = int(input("Enter a number: "))

    return number ** 2

# print(calculate_square())


# 48. FUNCTION WITH LIST

def calculate_average(numbers):

    if not numbers:
        return None

    return sum(numbers) / len(numbers)

marks = [80, 90, 70, 85]

print(calculate_average(marks))


# 49. FUNCTION WITH DICTIONARY

def student_details(data):

    for key, value in data.items():
        print(key, ":", value)

student = {
    "name": "Ram",
    "age": 22,
    "marks": 85
}

student_details(student)


# 50. PRACTICAL: SIMPLE CALCULATOR

def calculator(a, b, operator):

    if operator == "+":
        return a + b

    elif operator == "-":
        return a - b

    elif operator == "*":
        return a * b

    elif operator == "/":

        if b == 0:
            return "Cannot divide by zero"

        return a / b

    else:
        return "Invalid operator"

print(calculator(10, 5, "+"))
print(calculator(10, 5, "*"))


# 51. PRACTICAL: STUDENT GRADING SYSTEM

def calculate_grade(marks):

    if marks >= 90:
        return "A+"

    elif marks >= 80:
        return "A"

    elif marks >= 70:
        return "B"

    elif marks >= 60:
        return "C"

    elif marks >= 40:
        return "D"

    else:
        return "Fail"

print(calculate_grade(85))


# 52. PRACTICAL: BANK ACCOUNT

def deposit(balance, amount):

    if amount <= 0:
        return balance, "Invalid deposit amount"

    balance += amount

    return balance, "Deposit successful"


def withdraw(balance, amount):

    if amount <= 0:
        return balance, "Invalid withdrawal amount"

    if amount > balance:
        return balance, "Insufficient balance"

    balance -= amount

    return balance, "Withdrawal successful"


balance = 10000

balance, message = deposit(balance, 2000)
print(message, balance)

balance, message = withdraw(balance, 3000)
print(message, balance)


# 53. PRACTICAL: PASSWORD CHECKER

def check_password(password):

    if len(password) < 8:
        return "Too short"

    if not any(c.isupper() for c in password):
        return "Add uppercase letter"

    if not any(c.isdigit() for c in password):
        return "Add a number"

    return "Password meets basic requirements"

print(check_password("Python123"))


# 54. PRACTICAL: REMOVE DUPLICATES

def remove_duplicates(data):

    result = []

    for item in data:

        if item not in result:
            result.append(item)

    return result

numbers = [1, 2, 2, 3, 4, 4, 5]

print(remove_duplicates(numbers))


# 55. PRACTICAL: PRIME NUMBER CHECKER

def is_prime(n):

    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):

        if n % i == 0:
            return False

    return True

print(is_prime(17))


# 56. PRACTICAL: DATA CLEANING FUNCTION

def clean_data(data):

    cleaned = []

    for item in data:

        if item is not None:
            cleaned.append(item.strip().lower())

    return cleaned


names = [" Ram ", " SITA ", None, " Hari "]

print(clean_data(names))


# 57. PRACTICAL: REUSABLE ML PREPROCESSING FUNCTION

def clean_numeric_data(series):

    # Fill missing values using median.
    cleaned = series.fillna(series.median())

    return cleaned


# Example:
# import pandas as pd
#
# age = pd.Series([20, 25, None, 30, 35])
# print(clean_numeric_data(age))


# 58. MAIN FUNCTION

# A common Python program structure.

def main():

    print("Python Application Started")

    result = add(10, 20)

    print("Result:", result)


if __name__ == "__main__":
    main()


# ============================================================
# IMPORTANT FUNCTION CONCEPTS - QUICK REVISION
# ============================================================

# def             -> Define a function
# return          -> Return a result
# print()         -> Display output
# parameter       -> Variable in function definition
# argument        -> Value passed during calling
# *args           -> Variable positional arguments (tuple)
# **kwargs        -> Variable keyword arguments (dictionary)
# lambda          -> Anonymous function
# recursion       -> Function calling itself
# yield           -> Produce generator values
# decorator       -> Modify function behavior
# closure         -> Function remembers enclosing variables
# global          -> Access or modify global variable
# nonlocal        -> Modify enclosing function variable
# map()           -> Transform iterable elements
# filter()        -> Select iterable elements
# reduce()        -> Combine iterable elements
# docstring       -> Function documentation
# type hints      -> Describe expected data types
# partial()       -> Fix some function arguments
# lru_cache       -> Cache function results

