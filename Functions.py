#1. Function Without Parameters.
'''
def ashish():
    print("Welcome to Python")
ashish()
'''
#2. Function With Parameters.
'''
def add(a,b):
    result=a+b
    print("Sum is : ",result)
add(5,2)
'''
#3. Function With Return Value.
'''
def multiply(a,b):
    return a*b
result=multiply(2,3)
print("Multiplication : ",result)
'''
#4. Function With Input.
'''
def welcome_user():
    name=input("Enter Your Name : ")
    print(f"Welcome {name}")
welcome_user()
'''
#5. Chain return Value.
'''
def add(a,b):
    return a+b
def multiply(x):
    return x*2
    
"""use return value together"""
total=multiply(add(5,2))
print(f"Total : {total}")
'''
#5.1 Version using only print() Statement.

def add(a,b):
    print(f"Addition : ",a+b)
def multiply(x):
    print(f"Multiplication : ",x*2)

'''calling both functions seperately'''
add(5,2)
multiply(8)
