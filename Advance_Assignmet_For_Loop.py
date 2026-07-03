# Write a Python program that :-
#1) Uses a for loop to take 5 passwords as input from the user — one by one. 
#2) Add Three conditions for a valid password :- 
# • Minimum 8 characters.
# • Must contain @ 
# • Must contain at least 1 digit.
#3) For each password, print whether it is VALID or NOT valid. Also counts how many passwords were valid and invalid out of 5 inputs. 
# You can Use :- 
# • any(char.isdigit() for char in password) → checks if there's at least one digit in the password. 
# Note :-  
# • Counters valid_count and invalid_count help you track how many passwords passed or failed the check.

valid_count=0
invalid_count=0

for i in range(1,6):
    password=input(f"Enter a Password : {i}.")
    has_digit=any(char.isdigit() for char in password)
    if len(password)>=8 and "@" in password and has_digit:
        print(f"{password} : is VALID.")
        print("."*30)
        valid_count+=1
    else:
        print(f"{password} : is not VALID.")
        invalid_count+=1
print("-"*30)
print(f"Valid Password is : {valid_count}.")
print(f"Invalid Password is : {invalid_count}.")
