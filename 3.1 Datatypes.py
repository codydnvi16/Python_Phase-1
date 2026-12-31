#3.1 Create variables of int, float, string and boolean types.

"""age = int(input("Enter your age: "))
salary = float(input("Enter your salary: "))
name = input("Enter your name: ")
is_student = input("Are you a student? (yes/no): ")

is_student = is_student.lower() == "yes"  # here we convert yes/no into a boolean value
print("\n--- Student Details ---")
print("Age:", age)
print("Salary:", salary)
print("Name:", name)
print("Is Student:", is_student)"""


#3.2	Display the data type using type().
# Taking values from the user

"""age = int(input("Enter your age: "))
salary = float(input("Enter your salary: "))
name = input("Enter your name: ")
is_student = input("Are you a student? (yes/no): ").lower() == "yes"

# Displaying data types
print("Data type of age:", type(age))
print("Data type of salary:", type(salary))
print("Data type of name:", type(name))
print("Data type of is_student:", type(is_student))"""

#3.3 Convert an integer into a float.
"""num = int(input("Enter an integer: "))
result = float(num)  #  taking separate variable to store ..Converting integer into float
print("Original number:", num)
print("After converting into float:", result)
"""
#3.4 Convert a string number into an integer.

# Taking a number as a string
"""num = input("Enter a number: ")
result = int(num)  # Converting string into integer
print("Original value:", num)
print("After conversion:", result)
"""
#3.5 Take two numbers as input and calculate their sum after type conversion.

# Taking two numbers from the user
"""num1 = input("Enter the first number: ")
num2 = input("Enter the second number: ")
# Converting strings into integers
num1 = int(num1)
num2 = int(num2)
total = num1 + num2  # Calculating sum
print("Sum of two numbers:", total)
"""


