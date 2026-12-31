#7.1	Print numbers from 1 to 100 using a for loop.
"""for i in range(1, 101):
    print(i)"""

#7.2	Print even numbers between 1 and 50.
"""for i in range(1, 51):
    if i % 2 == 0:
        print(i)"""

#7.3	Print odd numbers between 1 and 50.
"""for i in range(1, 51):
    if i % 2 != 0:
        print(i)"""

#7.4	Print the multiplication table of a given number.
"""num = int(input("Enter a number: "))
for i in range(1, 11):
    print(num, "x", i, "=", num * i)"""

#7.5	Print the sum of first n natural numbers.
"""n = int(input("Enter a number: "))
sum = 0
for i in range(1, n + 1):
    sum += i
print("Sum of first", n, "natural numbers is:", sum)"""

#7.6    Print the factorial of a given number.
#Factorial means multiplying a number by all positive integers smaller than it, down to 1.
"""n = int(input("Enter a number: "))
factorial = 1
for i in range(1, n + 1):
    factorial *= i
print("Factorial of", n, "is:", factorial)"""

#7.7	Reverse a number using a loop.

"""num = input("Enter a number: ")
# Initializing an empty string
reverse = "" #empty string because we will build the reversed number one character at a time.
# Reversing the number
for i in num:
    reverse = i + reverse #adds the current character to the beginning of the previous result.

print("Reverse number:", reverse)
"""
#7.8	Count the digits in a given number.

"""num = input("Enter a number: ")
count = 0 # Initalizing counter
# Counting digits
for i in num:
    count = count + 1
print("Total digits:", count)"""

#7.9	Print a star triangle pattern.

"""rows = int(input("Enter number of rows: "))
# Printing the triangle
for i in range(1, rows + 1):
    for j in range(i):
        print("*", end=" ")
    print()"""
#end=" " tells Python to print a space instead of moving to the next line

#7.10	Use break and continue in separate programs.
# Printing numbers from 1 to 10
"""for i in range(1, 11):

    # Stop the loop when i becomes 6
    if i == 6:
        break
    print(i) """

# Printing numbers from 1 to 10 usig continue statement
"""for i in range(1, 11):

    # Skip number 6
    if i == 6:
        continue
    print(i)
"""
