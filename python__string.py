# 1. WHAT IS A STRING?

# String is a sequence of characters.
# Strings are ordered and immutable.
# Strings support indexing and slicing.
# Strings allow duplicate characters.
# Strings are written inside quotes.

name = "Python"
text = 'Hello World'
message = """Python is easy to learn."""

print(name)
print(type(name))

# Empty string
empty = ""


# 2. CREATING STRINGS

a = "Python"
b = 'Programming'
c = """Multiline
String"""

# Using str()
number = 100
result = str(number)

print(result)
print(type(result))

# Quotes inside strings
text = "It's a beautiful day"
text = 'He said "Hello"'

# Escape characters
print("Hello\nWorld")    # New line
print("Hello\tWorld")    # Tab
print("Python\\Java")    # Backslash
print("It\'s Python")    # Single quote
print("He said \"Hi\"")  # Double quote


# 3. STRING INDEXING

text = "PYTHON"

# Positive indexing
print(text[0])
print(text[1])
print(text[2])

# Negative indexing
print(text[-1])
print(text[-2])
print(text[-3])


# 4. STRING SLICING

text = "PYTHON PROGRAMMING"

# Start and stop
print(text[0:6])

# From beginning
print(text[:6])

# To end
print(text[7:])

# Full string
print(text[:])

# Step
print(text[::2])

# Reverse string
print(text[::-1])

# Negative slicing
print(text[-11:])


# 5. STRING IMMUTABILITY

text = "Python"

# Not allowed:
# text[0] = "J"

# Create a new string instead
text = "J" + text[1:]

print(text)


# 6. STRING CONCATENATION

first = "Hello"
second = "World"

result = first + " " + second

print(result)


# 7. STRING REPETITION

text = "Python "

print(text * 3)


# 8. STRING LENGTH

text = "Python Programming"

print(len(text))


# 9. STRING MEMBERSHIP

text = "Python Programming"

print("Python" in text)
print("Java" not in text)


# 10. STRING CASE CONVERSION METHODS

text = "python programming"

# upper() - Uppercase
print(text.upper())

# lower() - Lowercase
print("PYTHON".lower())

# capitalize() - First character uppercase
print(text.capitalize())

# title() - First letter of each word uppercase
print(text.title())

# swapcase() - Reverse character cases
print("PyThOn".swapcase())

# casefold() - Strong lowercase for caseless matching
print("PYTHON".casefold())


# 11. STRING SEARCH METHODS

text = "Python is easy and Python is powerful"

# find() - First occurrence index, -1 if absent
print(text.find("Python"))

# rfind() - Last occurrence
print(text.rfind("Python"))

# index() - First occurrence, ValueError if absent
print(text.index("easy"))

# rindex() - Last occurrence
print(text.rindex("Python"))

# count() - Count occurrences
print(text.count("Python"))

# startswith()
print(text.startswith("Python"))

# endswith()
print(text.endswith("powerful"))


# 12. STRING REPLACEMENT

text = "I love Java"

# replace(old, new)
result = text.replace("Java", "Python")

print(result)

# Replace limited occurrences
text = "apple apple apple"
print(text.replace("apple", "mango", 2))


# 13. STRING SPLITTING

text = "Python is easy to learn"

# split() - Convert string to list
words = text.split()

print(words)

# Split using comma
data = "Ram,Sita,Hari"
print(data.split(","))

# Split with maximum splits
print(data.split(" ", 2))

# rsplit() - Split from right
text = "Python is easy"
print(text.rsplit(" ", 1))

# splitlines() - Split at line boundaries
text = "Python\nJava\nSQL"
print(text.splitlines())


# 14. STRING JOINING

words = ["Python", "is", "powerful"]

# join() - Combine list elements
result = " ".join(words)

print(result)

# Join using comma
print(",".join(words))

# Join using hyphen
print("-".join(words))


# 15. STRING STRIPPING METHODS

text = "   Python Programming   "

# strip() - Remove whitespace from both sides
print(text.strip())

# lstrip() - Remove left whitespace
print(text.lstrip())

# rstrip() - Remove right whitespace
print(text.rstrip())

# Remove specific characters from ends
text = "***Python***"

print(text.strip("*"))


# 16. STRING VALIDATION METHODS

text = "Python"

# isalpha() - Only alphabetic characters
print(text.isalpha())

# isdigit() - Only digits
print("12345".isdigit())

# isdecimal() - Only decimal characters
print("12345".isdecimal())

# isnumeric() - Numeric characters
print("12345".isnumeric())

# isalnum() - Letters and numbers
print("Python123".isalnum())

# isspace() - Only whitespace
print("   ".isspace())

# islower()
print("python".islower())

# isupper()
print("PYTHON".isupper())

# istitle()
print("Python Programming".istitle())

# isidentifier() - Valid Python identifier?
print("student_name".isidentifier())

# isascii()
print("Python123".isascii())

# isprintable()
print("Hello".isprintable())


# 17. STRING ALIGNMENT METHODS

text = "Python"

# center()
print(text.center(20, "-"))

# ljust()
print(text.ljust(20, "-"))

# rjust()
print(text.rjust(20, "-"))

# zfill() - Fill with leading zeros
number = "25"
print(number.zfill(5))


# 18. STRING PARTITION METHODS

text = "Python is powerful"

# partition() - Split into three parts
print(text.partition("is"))

# rpartition() - Split from right
print(text.rpartition("is"))


# 19. STRING PREFIX AND SUFFIX REMOVAL

text = "PythonProgramming"

# removeprefix()
print(text.removeprefix("Python"))

# removesuffix()
print(text.removesuffix("Programming"))


# 20. STRING FORMATTING

name = "Ram"
age = 22

# f-string
print(f"My name is {name} and I am {age} years old.")

# format()
print("My name is {} and I am {} years old.".format(name, age))

# Positional formatting
print("{1} is learning {0}".format("Python", "Ram"))

# Named formatting
print("{name} is {age} years old".format(name="Ram", age=22))

# Percentage formatting
marks = 85
print("Marks: %d" % marks)


# 21. ADVANCED F-STRING FORMATTING

price = 12345.6789

# Decimal places
print(f"{price:.2f}")

# Thousands separator
print(f"{price:,.2f}")

# Percentage
ratio = 0.85
print(f"{ratio:.1%}")

# Alignment
name = "Python"

print(f"{name:<15}")  # Left
print(f"{name:>15}")  # Right
print(f"{name:^15}")  # Center

# Padding with zeros
number = 25
print(f"{number:05d}")


# 22. RAW STRINGS

# Useful for file paths and regular expressions

path = r"C:\Users\Python\Documents"

print(path)


# 23. ESCAPE CHARACTERS

print("Hello\nWorld")
print("Hello\tWorld")
print("Backslash: \\")
print("Single quote: \'")
print("Double quote: \"")


# 24. LOOP THROUGH STRING

text = "Python"

for char in text:
    print(char)

# Using range()
for i in range(len(text)):
    print(i, text[i])

# Using enumerate()
for index, char in enumerate(text):
    print(index, char)


# 25. STRING COMPREHENSION

# Strings do not have direct comprehension syntax.
# Use a generator or list comprehension.

text = "python"

result = "".join(char.upper() for char in text)

print(result)

# Filter vowels
text = "programming"

vowels = [char for char in text if char in "aeiou"]

print(vowels)


# 26. BUILT-IN FUNCTIONS WITH STRINGS

text = "Python Programming"

print(len(text))
print(max(text))
print(min(text))
print(sorted(text))
print(list(text))
print(tuple(text))
print(set(text))


# 27. STRING COMPARISON

a = "Python"
b = "Python"
c = "Java"

print(a == b)
print(a != c)
print(a > c)
print(a < c)


# 28. STRING ENCODING AND DECODING

text = "Python"

# String to bytes
encoded = text.encode("utf-8")

print(encoded)

# Bytes to string
decoded = encoded.decode("utf-8")

print(decoded)


# 29. REGULAR EXPRESSIONS (REGEX)

import re

text = "My phone number is 9841234567"

# Find digits
print(re.findall(r"\d+", text))

# Find words
print(re.findall(r"\w+", text))

# Search pattern
result = re.search(r"\d{10}", text)

if result:
    print("Phone number found:", result.group())

# Match from beginning
print(re.match(r"My", text))

# Replace pattern
print(re.sub(r"\d", "*", text))

# Split using regex
print(re.split(r"\s+", "Python is easy"))


# 30. COMMON REGEX SYMBOLS

# \d  - Digit
# \D  - Non-digit
# \w  - Word character
# \W  - Non-word character
# \s  - Whitespace
# \S  - Non-whitespace
# .   - Any character except newline by default
# ^   - Beginning of string
# $   - End of string
# *   - Zero or more
# +   - One or more
# ?   - Zero or one
# {n} - Exactly n repetitions
# []  - Character set
# ()  - Capturing group
# |   - OR


# 31. PRACTICAL: COUNT VOWELS

text = "Python Programming"

vowels = "aeiou"
count = 0

for char in text.lower():

    if char in vowels:
        count += 1

print("Vowels:", count)


# 32. PRACTICAL: COUNT CHARACTERS

text = "programming"

frequency = {}

for char in text:

    frequency[char] = frequency.get(char, 0) + 1

print(frequency)


# 33. PRACTICAL: REVERSE STRING

text = "Python"

# Slicing method
print(text[::-1])

# Loop method
reversed_text = ""

for char in text:
    reversed_text = char + reversed_text

print(reversed_text)


# 34. PRACTICAL: PALINDROME CHECK

text = "madam"

if text == text[::-1]:
    print("Palindrome")
else:
    print("Not palindrome")


# 35. PRACTICAL: REMOVE SPACES

text = "Python is very powerful"

result = text.replace(" ", "")

print(result)


# 36. PRACTICAL: WORD COUNT

sentence = "Python is easy and Python is powerful"

words = sentence.split()

print("Word count:", len(words))


# 37. PRACTICAL: FIND LONGEST WORD

sentence = "Python programming is very interesting"

words = sentence.split()

longest = max(words, key=len)

print("Longest word:", longest)


# 38. PRACTICAL: CAPITALIZE EACH WORD

sentence = "python is easy to learn"

result = sentence.title()

print(result)


# 39. PRACTICAL: CHECK EMAIL FORMAT

email = "ram@example.com"

pattern = r"^[\w.-]+@[\w.-]+\.[A-Za-z]{2,}$"

if re.fullmatch(pattern, email):
    print("Valid format")
else:
    print("Invalid format")

# Note: Regex checks format, not whether the email exists.


# 40. PRACTICAL: EXTRACT NUMBERS

text = "I have 10 apples and 20 mangoes"

numbers = re.findall(r"\d+", text)

print(numbers)


# 41. PRACTICAL: CLEAN TEXT DATA

text = "   PYTHON Programming!!!   "

# Remove extra whitespace
cleaned = text.strip()

# Convert to lowercase
cleaned = cleaned.lower()

# Remove punctuation
cleaned = re.sub(r"[^\w\s]", "", cleaned)

print(cleaned)


# 42. PRACTICAL: USERNAME VALIDATION

username = "ram_python123"

pattern = r"^[A-Za-z][A-Za-z0-9_]{4,14}$"

if re.fullmatch(pattern, username):
    print("Valid username")
else:
    print("Invalid username")

# Starts with a letter.
# Total length: 5 to 15 characters.


# 43. PRACTICAL: PASSWORD VALIDATION

password = "Python@123"

has_upper = any(c.isupper() for c in password)
has_lower = any(c.islower() for c in password)
has_digit = any(c.isdigit() for c in password)
has_special = any(not c.isalnum() for c in password)

if (len(password) >= 8 and has_upper and
    has_lower and has_digit and has_special):

    print("Password meets basic requirements")

else:
    print("Password does not meet requirements")


# 44. ALL STRING METHODS QUICK REVISION

# upper()
# lower()
# capitalize()
# title()
# swapcase()
# casefold()
# find()
# rfind()
# index()
# rindex()
# count()
# startswith()
# endswith()
# replace()
# split()
# rsplit()
# splitlines()
# join()
# strip()
# lstrip()
# rstrip()
# isalpha()
# isdigit()
# isdecimal()
# isnumeric()
# isalnum()
# isspace()
# islower()
# isupper()
# istitle()
# isidentifier()
# isascii()
# isprintable()
# center()
# ljust()
# rjust()
# zfill()
# partition()
# rpartition()
# removeprefix()
# removesuffix()
# encode()
# format()
# format_map()


# 45. IMPORTANT STRING CONCEPTS

# String:
# Sequence of characters.

# Immutable:
# Cannot directly modify individual characters.

# Indexing:
# Access individual characters.

# Slicing:
# Extract a portion of string.

# Concatenation:
# Combine strings.

# Formatting:
# Insert values into strings.

# Escape characters:
# Special characters like \n and \t.

# Regex:
# Pattern matching and text extraction.

# Encoding:
# Convert string to bytes.

# Decoding:
# Convert bytes to string.


