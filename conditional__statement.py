# 1. WHAT IS A CONDITIONAL STATEMENT?

# Conditional statements execute code based on conditions.
# Main conditional statements:
# if
# elif
# else


# 2. IF STATEMENT

age = 20

if age >= 18:
    print("You are eligible to vote")


# 3. IF-ELSE STATEMENT

age = 16

if age >= 18:
    print("Adult")
else:
    print("Minor")


# 4. IF-ELIF-ELSE STATEMENT

marks = 75

if marks >= 90:
    print("Grade A+")

elif marks >= 80:
    print("Grade A")

elif marks >= 70:
    print("Grade B")

elif marks >= 60:
    print("Grade C")

else:
    print("Fail")


# 5. MULTIPLE CONDITIONS USING AND

age = 25
income = 50000

if age >= 18 and income >= 30000:
    print("Eligible")
else:
    print("Not Eligible")


# 6. MULTIPLE CONDITIONS USING OR

day = "Saturday"

if day == "Saturday" or day == "Sunday":
    print("Weekend")
else:
    print("Working day")


# 7. NOT OPERATOR

is_logged_in = False

if not is_logged_in:
    print("Please login")
else:
    print("Welcome")


# 8. COMPARISON OPERATORS

a = 10
b = 20

print(a == b)  # Equal
print(a != b)  # Not equal
print(a > b)   # Greater than
print(a < b)   # Less than
print(a >= b)  # Greater or equal
print(a <= b)  # Less or equal


# 9. NESTED IF STATEMENT

age = 25
has_license = True

if age >= 18:

    if has_license:
        print("You can drive")

    else:
        print("You need a driving license")

else:
    print("You are underage")


# 10. IF INSIDE ELIF

marks = 85
attendance = 90

if marks >= 80:

    if attendance >= 75:
        print("Excellent performance")

    else:
        print("Attendance shortage")

elif marks >= 50:
    print("Passed")

else:
    print("Failed")


# 11. SHORT-HAND IF

age = 20

if age >= 18: print("Adult")


# 12. SHORT-HAND IF-ELSE (TERNARY OPERATOR)

age = 17

result = "Adult" if age >= 18 else "Minor"

print(result)


# 13. NESTED TERNARY OPERATOR

marks = 75

grade = (
    "A" if marks >= 80
    else "B" if marks >= 60
    else "C" if marks >= 40
    else "Fail"
)

print(grade)


# 14. MEMBERSHIP OPERATORS IN CONDITIONS

fruits = ["apple", "banana", "mango"]

if "apple" in fruits:
    print("Apple is available")

if "orange" not in fruits:
    print("Orange is unavailable")


# 15. IDENTITY OPERATORS

a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(a is b)
print(a is c)
print(a == c)

# is checks object identity
# == checks value equality


# 16. TRUTHY AND FALSY VALUES

# Falsy values:
# False, None, 0, 0.0, "", [], {}, set(), ()

# Other non-empty/non-zero values are generally truthy.

name = ""

if name:
    print("Name exists")
else:
    print("Name is empty")


# 17. CHECKING EMPTY COLLECTIONS

numbers = []

if not numbers:
    print("List is empty")
else:
    print("List contains data")


# 18. CHECKING NONE

value = None

if value is None:
    print("No value available")
else:
    print(value)


# 19. CHECKING POSITIVE, NEGATIVE AND ZERO

number = -10

if number > 0:
    print("Positive")

elif number < 0:
    print("Negative")

else:
    print("Zero")


# 20. EVEN AND ODD

number = 15

if number % 2 == 0:
    print("Even")
else:
    print("Odd")


# 21. DIVISIBILITY CHECK

number = 30

if number % 3 == 0 and number % 5 == 0:
    print("Divisible by both 3 and 5")

elif number % 3 == 0:
    print("Divisible by 3")

elif number % 5 == 0:
    print("Divisible by 5")

else:
    print("Not divisible by 3 or 5")


# 22. CHAINED COMPARISON

age = 25

if 18 <= age <= 60:
    print("Working age")
else:
    print("Outside working age")


# 23. MATCH-CASE (PYTHON 3.10+)

# Alternative to multiple elif conditions.

day = 3

match day:

    case 1:
        print("Sunday")

    case 2:
        print("Monday")

    case 3:
        print("Tuesday")

    case 4:
        print("Wednesday")

    case _:
        print("Invalid day")


# 24. MATCH-CASE WITH STRINGS

command = "start"

match command:

    case "start":
        print("Starting program")

    case "stop":
        print("Stopping program")

    case "pause":
        print("Pausing program")

    case _:
        print("Unknown command")


# 25. MATCH-CASE WITH GUARD CONDITIONS

number = 15

match number:

    case n if n > 0:
        print("Positive")

    case n if n < 0:
        print("Negative")

    case _:
        print("Zero")


# 26. PRACTICAL EXAMPLE: STUDENT GRADING

marks = 85

if 0 <= marks <= 100:

    if marks >= 90:
        grade = "A+"

    elif marks >= 80:
        grade = "A"

    elif marks >= 70:
        grade = "B"

    elif marks >= 60:
        grade = "C"

    elif marks >= 40:
        grade = "D"

    else:
        grade = "Fail"

    print("Grade:", grade)

else:
    print("Invalid marks")


# 27. PRACTICAL EXAMPLE: LOGIN SYSTEM

username = "admin"
password = "python123"

input_username = input("Username: ")
input_password = input("Password: ")

if input_username == username and input_password == password:
    print("Login successful")

elif input_username != username:
    print("Incorrect username")

else:
    print("Incorrect password")


# 28. PRACTICAL EXAMPLE: LOAN ELIGIBILITY

age = 25
monthly_income = 50000
credit_score = 750

if age >= 18 and monthly_income >= 30000 and credit_score >= 650:
    print("Eligible for loan")

else:
    print("Not eligible for loan")


# 29. PRACTICAL EXAMPLE: DISCOUNT SYSTEM

purchase = 5000

if purchase >= 10000:
    discount = 20

elif purchase >= 5000:
    discount = 10

elif purchase >= 2000:
    discount = 5

else:
    discount = 0

final_price = purchase - (purchase * discount / 100)

print("Discount:", discount, "%")
print("Final price:", final_price)


# 30. PRACTICAL EXAMPLE: ATM WITHDRAWAL

balance = 10000
withdrawal = 3000

if withdrawal <= 0:
    print("Invalid amount")

elif withdrawal > balance:
    print("Insufficient balance")

elif withdrawal % 100 != 0:
    print("Enter amount in multiples of 100")

else:
    balance -= withdrawal
    print("Withdrawal successful")
    print("Remaining balance:", balance)


# 31. PRACTICAL EXAMPLE: LEAP YEAR

year = 2024

if year % 400 == 0:
    print("Leap year")

elif year % 100 == 0:
    print("Not a leap year")

elif year % 4 == 0:
    print("Leap year")

else:
    print("Not a leap year")


# 32. PRACTICAL EXAMPLE: LARGEST OF THREE NUMBERS

a = 10
b = 25
c = 15

if a >= b and a >= c:
    print("Largest:", a)

elif b >= a and b >= c:
    print("Largest:", b)

else:
    print("Largest:", c)


# 33. CONDITIONAL STATEMENTS WITH LOOPS

numbers = [10, 15, 20, 25, 30]

for num in numbers:

    if num % 2 == 0:
        print(num, "Even")

    else:
        print(num, "Odd")


# 34. FILTERING DATA USING CONDITIONS

ages = [12, 18, 25, 15, 30, 16]

adults = []

for age in ages:

    if age >= 18:
        adults.append(age)

print(adults)


# 35. CONDITIONAL LIST COMPREHENSION

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_numbers = [x for x in numbers if x % 2 == 0]

print(even_numbers)


# 36. CONDITIONAL DICTIONARY COMPREHENSION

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


# 37. IMPORTANT CONDITIONAL KEYWORDS

# if       = Checks a condition
# elif     = Checks another condition
# else     = Executes when previous conditions are false
# and      = Both conditions must be True
# or       = At least one condition must be True
# not      = Reverses Boolean result
# in       = Checks membership
# is       = Checks object identity
# match    = Pattern matching
# case     = Defines a matching pattern
# pass     = Empty placeholder statement


# ==========================================
# END OF CONDITIONAL STATEMENTS
# ==========================================
