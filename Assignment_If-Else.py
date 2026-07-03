# Assignment on IF, Else Conditions :- 
'''
#1. Take an integer input from the user. If it is greater than 100, print "Big Number", else print "Small Number". 
num=int(input("Enter a Number : "))
if num>100:
    print("Big Number")
else:
    print("Small Number")
'''
#2. Ask the user for their name and age. If age is 60 or more, print "Senior Citizen", otherwise print "Adult". 
'''
name=input("Enter Your Name : ")
age=int(input("Enter Your Age : "))
if age>=60:
    print("Senior Citizen")
else:
    print("Adult")
'''
#3.	Ask for two numbers and print the larger one using if-else.
'''
num1=float(input("Entert a First Number : "))
num2=float(input("Enter a Second Number : "))
if num1>=num2:
    print("Larger Number is: ",num1)
else:
    print("Larger Number is: ",num2)
'''
#4.	Ask for a password. If the entered password is "skill@123", print "Login Successful", else print "Access Denied".
password=input("Enter Your Password : ")
if password=="skill@123":
    print("Login Successful")
else:
    print("Access Denied")
