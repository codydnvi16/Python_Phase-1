#6.1	Check whether a number is positive, negative or zero.
"""num = float(input("Enter a number: "))
if num > 0:  #given number is greater than zero, then it is positive
    print("The number is positive.")
elif num < 0:  #given number is less than zero, then it is negative
    print("The number is negative.")
else:
    print("The number is zero.")"""

#6.2	Check whether a number is even or odd.
"""num = int(input("Enter a number: "))
if num % 2 == 0: #if the remainder when the number is divided by 2 is zero, then it is even
    print("The number is even.")
else:
    print("The number is odd.")"""

#6.3	Find the largest between two numbers.
"""num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
if num1 > num2:  #if the first number is greater than the second number, then it is the largest
    print("The largest number is:", num1)
else:
    print("The largest number is:", num2)"""

#6.4	Find the largest among three numbers.
"""num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
num3 = float(input("Enter the third number: "))

if num1 >= num2 and num1 >= num3:  #if the first number is greater than or equal to both the
                                    second and third numbers, then it is the largest
    print("The largest number is:", num1)

elif num2 >= num1 and num2 >= num3:   #if the second number is greater than or equal to both
                                      the first and third numbers, then it is the largest
    print("The largest number is:", num2)
else:                #if the third number is greater than both the first and second numbers,
                     then it is the largest
    print("The largest number is:", num3)"""

#6.5	Check whether a student has passed or failed.

"""marks = float(input("Enter the student's marks: "))
if marks >= 40: #if the marks are greater than or equal to 40, then the student has passed
    print("The student has passed.")
else:
    print("The student has failed.")"""

#6.6	Create a grade calculator using marks.
"""marks = float(input("Enter the student's marks: "))
if marks >= 80:    #if the marks are greater than or equal to 80, then an A grade
    print("The student has scored an A grade.")
elif marks >= 60:  #if the marks are greater than or equal to 60, then  a B grade
    print("The student has scored a B grade.")
elif marks >= 40:  #if the marks are greater than or equal to 40, then a C grade
    print("The student has scored a C grade.")
else:              #if the marks are less than 40, then failed
    print("The student has failed.")
"""
#6.7	Check whether a year is a leap year.
"""year = int(input("Enter a year: "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0): 
#if the year is divisible by 4 and not divisible by 100, or if it is divisible by 400, 
# then it is a leap year

    print("The year is a leap year.")
else:
    print("The year is not a leap year.")"""

#6.8	Create a simple calculator using if-elif-else.

"""num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
operator = input("Enter the operator (+, -, *, /): ")

if operator == "+":
    result = num1 + num2
    print("The result is:", result)
elif operator == "-":
    result = num1 - num2
    print("The result is:", result)
elif operator == "*":
    result = num1 * num2
    print("The result is:", result)
elif operator == "/":
    if num2 != 0:
        result = num1 / num2
        print("The result is:", result)
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Error: Invalid operator.")"""


