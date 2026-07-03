#1. NORMAL USE :-
#1.1 Print 1 to 5 numbers.
'''
for i in range(1,6):
    print(i)
'''
#1.2 Print Your Name.
'''
for i in range(3):
    print("Ashish")
'''
#1.3 Print Even Numbers from range 2 to 10.
'''
for i in range(2,11,2):
    print(i
'''
#1.4 Print Even Numbers from range 1 to 11.
'''
for i in range(1,11,2):
    print(i)
'''
#1.5 Looping Through using List.
'''
fruits=["apple","orange","banana"]
for i in fruits:
    print(i)
'''
#1.6 Looping Through using String.
'''
name="ASHISH"
for i in name:
    print(i)
'''
#2. PRACTICAL USE :-
#2.1 Email sent to employees.
'''
employees=["Ajay","Ashish","Riya","Pooja","Ankita","Julee"]
for i in employees:
    print(f"Email sent to : {i}")
'''
#2.2 Password Validator.

password=["skill123","admin@123","pass@1","abc@12345"]
for i in password:
    if len(i)>=8 and "@" in i:
        print(f"{i} : is Valid Password.")
    else:
        print(f"{i} : is not Valid Password.")
