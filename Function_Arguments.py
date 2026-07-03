#1. Required Arguments.
'''
def greet(name,age):
    print(f"Hello {name}. You are {age} years old.")
greet("Ashish",20)
'''
#2. Default Argumnets.
'''
def greet(name,country="India"):
    print(f"Hello {name}, you belong from {country}.")
greet("Ashish")
greet("Kapil",country="USA")
'''
#3. Keyword Arguments.
'''
def student(name,course):
    print(f"Hello {name}, you are master of {course}.")
student(name="Ashish",course="Python")
student(course="Java",name="Kapil")
'''
#5. Arbitrary Arguments :- Store Value In "Tuple".
'''
def total_marks(*marks):
    print(f"Your total marks are : {marks}.")
    print(f"Total marks : ",sum(marks))
total_marks(10,20,30,40,50)
'''
#6. Arbitrary Keyword Arguments :- Store Value In "Dictonary".

def student_detail(**details):
    for a,b in details.items():
        print( f"{a} : {b}")
student_detail(Name="Ashish",Age=20,Rank="1st Division",Hobby="Listening Music & Playing Cricket.")
