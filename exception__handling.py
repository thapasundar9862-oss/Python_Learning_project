# # Python Exception Handling

# **Exception Handling:** Exception handling is a way to handle errors in a Python program without stopping the program unexpectedly.

# **Why use it?**
# - To handle errors safely.
# - To prevent unexpected program crashes.
# - To display meaningful error messages.

# **try:** Used to write code that may cause an error.

# **except:** Used to handle an error.

# **else:** Runs when no error occurs.

# **finally:** Always runs, whether an error occurs or not.

# **raise:** Used to create an exception manually.

# **as:** Used to store an exception in a variable.

# **Exception:** A general class used to catch most common exceptions.

# **Custom Exception:** Used to create our own exception class.

# **Nested Exception:** A try-except block inside another try-except block.

# **Multiple Exceptions:** Used to handle different errors separately or together.

# **with:** Automatically manages resources such as files.

# **assert:** Checks whether a condition is true; otherwise, raises AssertionError.

# **Re-raising:** Raises the same exception again after catching it.

# **Exception Chaining:** Connects a new exception to the original exception using `from`.

# ---

# ## Example

# ```python
try:
    number = int(input("Enter a number: "))
    result = 100 / number

except ValueError:
    print("Please enter a valid number.")

except ZeroDivisionError:
    print("Cannot divide by zero.")

else:
    print("Result:", result)

finally:
    print("Program completed.")


## Mini Project: ATM Withdrawal

# 30