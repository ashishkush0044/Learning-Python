# Assignment on Nested IF :- 
 
#1.	Login and role access :-

# Write a Python program that performs the following steps:- 
#. Ask the user to enter a username. 
#. Ask the user to enter a password. 
#. If the username is "admin": 
#. Then check if the password is "admin123": 
# ▪	If both are correct, print: 
#      "Welcome, Admin!" 
# ▪	Else, print: 
#     "Incorrect password." 
#. If the username is not "admin": 
# ▪	Print: 
#   "Invalid username." 
'''
name=input("Enter a username : ")
password=input("Enter a password : "))
if name=="admin":
    if password=="admin123":
        print("Welcome, Admin!")
    else:
        print("Incorrect password")
else:
    print("Invalid username.")
'''
#2.	Age + License Check :-
 
#• Ask for user age. 
#• If age >= 18: 
#• Ask if they have a license (yes or no). 
# ▪	If yes → print “You can drive.” 
# ▪	If no → print “Get a license first.” 
#• Else → print “You are underage.” 
'''
age=int(input("Enter your age : "))
if age>=18:
    ask=input("You have a license : ")
    if ask=="yes":
        print("You can drive.")
    else:
        if ask=="no":
            print("Get a license first.")
else:
    print("You are underage.")
'''
#3.	Simple ATM Simulator :-

#• Ask for pin (use 1234 as correct pin) 
# ▪	If pin is correct: 
#• Ask for withdrawal amount
# ▪	If amount <= 10000 → print “Transaction Successful”
# ▪	Else → print “Limit Exceeded”
#. If the pin is incorrect: 
# ▪	Print:  
#    “Wrong Pin!” 

pin=int(input("Enter your pin : "))
if pin==1234:
    amount=int(input("Enter withdrawal amount : "))
    if amount<=10000:
        print("Transaction Successful")
    else:
        print("Limit Exceeded")
else:
    print("Wrong Pin!")
