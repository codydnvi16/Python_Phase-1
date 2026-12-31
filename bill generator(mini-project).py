 # bill generator program 

 #taking value from the user-first

name= input ("enter your name:")
unit=int (input("enter your electricity unit consumed:"))

 #now calculating the bill as per the unit given

if unit <=100:
 bill = unit*2  #here for unit=100 its cost= 2 rupees per unit

elif unit <=200:
 bill = 100*2 + (unit-100)*3  #here for unit=200 its cost= 3 rupees per unit

elif unit<=300:
 bill = 100*2 + 100*3 + (unit-200)*5  #here for unit=300 its cost= 5 rupees per unit

else:
 bill = 100*2 + 100*3 +100*5 + (unit-300)*10  #here for unit>300 its cost= 10 rupees per unit

# Adding fixed meter charge
total = bill + 50

# Printing final bill

print("\nCustomer Name:", name)
print("Units Consumed:", unit)
print("Electricity Bill:", bill)
print("Total Bill:", total)
 
 