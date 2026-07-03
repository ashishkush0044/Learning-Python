# Python Assignment :- Validate 5 Passwords Using for Loop
# Assignment Title :- Check Password Validity for Multiple Users 

# Problem Statement :-

# Write a Python program that:-
#1. Uses a for loop to take 5 passwords as input from the user — one by one. 
#2. For each password, check if: 
#       .  It has at least 8 characters
#       .  It contains the @ symbol 
#3. For each password, print whether it is VALID or NOT valid. 

for i in range(1,6):
    password=input(f"Enter Your Password : {i}. ")
    if len(password)>=8 and "@" in password:
        print(f"{password} : is VALID.")
    else:
        print(f"{password} : NOT valid.")
