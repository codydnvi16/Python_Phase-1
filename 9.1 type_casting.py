#9.1	Convert integer to float.
"""integer = int(input("Enter an integer: "))
float_value = float(integer)  # Converting integer to float
print("Float value:", float_value)
"""

#9.2	Convert float to integer.
"""float_value = float(input("Enter a float: "))
integer_value = int(float_value) # Converting float to integer
print("Integer value:", integer_value)
"""

#9.3	Convert integer to string.
"""integer = int(input("Enter an integer: "))
string_value = str(integer)  # Converting integer to string
print("String value:", string_value)"""

#9.4	Convert string to integer and float.
"""string_value = input("Enter a string: ")
integer_value = int(string_value)  # Converting string to integer
float_value = float(string_value)  # Converting string to float
print("Integer value:", integer_value)
print("Float value:", float_value)"""

#9.5	Take user input for two numbers and perform arithmetic operations after conversion.
# Take two numbers from the user
"""num1 = input("Enter the first number: ")
num2 = input("Enter the second number: ")

num1 = float(num1)  # Convert both inputs into float
num2 = float(num2)

# Perform arithmetic operations
addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2
# Check whether the second number is not zero
if num2 != 0:
    division = num1 / num2
else:
    division = "Cannot divide by zero"

print("Addition:", addition)
print("Subtraction:", subtraction)
print("Multiplication:", multiplication)
print("Division:", division)
"""