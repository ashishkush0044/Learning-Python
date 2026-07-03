# CREATING CALCULATOR USING FUNCTION :-
"""
output :- Please select a operation to calculation :
1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Average
else:
    Invalid operator. Please select a proper operator to calculation.
"""
def addition(a,b):
    return a+b
def subtraction(a,b):
    return a-b
def multiplication(a,b):
    return a*b
def division(a,b):
    return a/b
def average(a,b):
    return (a+b)/2

print(f"Please select a operator to calculation : \n"
        "1. Addition\n"
        "2. Subtraction\n"
        "3. Multiplication\n"
        "4. Division\n"
        "5. Average\n")

select=int(input(f"Select a operation to calculation from 1,2,3,4,5 : "))

num1=int(input(f"Enter first value : "))
num2=int(input(f"Enter second value : "))

if select==1:
    print(num1, "+", num2, "=", addition(num1,num2))
elif select==2:
    print(num1, "-", num2, "=", subtraction(num1,num2))
elif select==3:
    print(num1, "*", num2, "=", multiplication(num1,num2))
elif select==4:
    print(num1, "/", num2, "=", division(num1,num2))
elif select==5:
    print("average of", num1, "and", num2, "=", average(num1,num2))
else:
    print("Invalid operator. Please select a proper operator to calculation.")
