
# 1. WHAT IS FILE HANDLING?

# File handling allows Python to work with external files.
# Main operations:
# Create, Read, Write, Append, Update, Delete.

# open() is used to open a file.

# file = open("example.txt", "r")

# file.close()


# 2. FILE OPENING MODES

# "r"  = Read
# "w"  = Write (creates or overwrites file)
# "a"  = Append (adds content at the end)
# "x"  = Create (raises error if file exists)
# "b"  = Binary mode
# "t"  = Text mode (default)
# "+"  = Read and write mode

# Examples:

# open("data.txt", "r")
# open("data.txt", "w")
# open("data.txt", "a")
# open("data.txt", "x")
# open("image.jpg", "rb")
# open("data.txt", "r+")


# 3. CREATE A FILE

# "w" creates a file if it does not exist.
# If it exists, previous content is overwritten.

file =open("sample.txt", "w")

file.write("Hello Python. i am learnig you file handling.\n I am learning how to create a file in python.\nA")


file.close()

# # 4. READ A FILE

# file = open("sample.txt", "r")
# data=file.read()
# print(data) 
# file.close()

# # 5. readline (read line by line)
# file = open("sample.txt","r")
# print(file.readline())
# file.close()  

# 6.write a file
file = open("sample.txt", "w")
file.write("Hello Python. I am learning file handling.\nI am learning how to create a file in Python.\nThis is the third line.")
file.close()

# 7. append a file
file = open("sample.txt", "a")
file.write("\nThis is the fourth line.")
file.close()

# 8,most important concept is with statement
# It automatically closes the file after the block of code is executed.

# with open("sample.txt", "r") as file:
#     data = file.read()
#     print(data)

    # 8.tell() method returns the current position of the file pointer.
# with open("sample.txt", "r") as file:
#  print(file.tell())  # Output: 0 (initial position)
# file.read(10)       # Read first 10 characters
# print(file.tell())  # Output: 10 (after reading 10 characters)

# 9. seek() method is used to change the position of the file pointer.
with open("sample.txt", "r") as file:
    print(file.tell())  # Output: 0 (initial position)
    file.read(10)       # Read first 10 characters
    print(file.tell())  # Output: 10 (after reading 10 characters)
    file.seek(0)        # Move the pointer back to the beginning
    print(file.tell())  # Output: 0 (after seeking to the beginning)


# delete a file
# import os
# os.remove("sample.txt")

# join() method is used to join the elements of an iterable (like a list or tuple) into a single string, with a specified separator between each element.
# Example:  
import json
students ={
    "students": [
        {"name": "Alice", "age": 20, "major": "Computer Science"},
        {"name": "Bob", "age": 22, "major": "Mathematics"},
        {"name": "Charlie", "age": 21, "major": "Physics"}
    ]
}
# write json data to a file
with open("students.json", "w") as file:
    json.dump(students, file, indent=4)

# read json data from a file
with open("students.json", "r") as file:
    data = json.load(file)
    print(data)

