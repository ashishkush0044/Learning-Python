#1 Number DataTypes - Integer , Float , Complex

#1.1 Integer Number - Whole Number
a=10
print(a)
print("Data type of a is",type(a))

#1.2 Float Numner - Decimal Number
b=3.5
print(b)
print("Data type of b is",type(b))

#1.3 Complex Number
c=3+4j
print(c)
print("Data type of c is",type(c))

#Calculation of complex number datatype
z1=1+3j
z2=2+4j
z3=z1+z2
print(z3)
print("Data type of z3 is",type(z3))

#2 String DataType - Text datatype
name="Ashish"
name1="Ravi"
print(name)
print("Data type of name is",type(name))
print(name1)
print("Data type of name1 is",type(name1))

#3 Boolean(bool) Datatypes - True or False
status=True
print(status)
print("Data type of status is",type(status))

#4 Sequence DataTypes - List , Tuple , Range

#4.1 List DataType
subject1=["maths","english","physics","chemistry","Biology"]
print(subject1)
print("Data type of subject1 is",type(subject1))

#4.2 Tuple DataType
subject2=("maths","english","physics","chemistry","biology",32)
print(subject2)
print("Data type of subject2 is",type(subject2))

#4.3 Range DataType
r=range(1,21)
print(r)
print(list(r))
print("Data type of r is",type(r))

#5 Dictionary(Dict) DataType - Key value pair
my_data={"name":"Ashish","Age":20}
print(my_data)
print("Data type of my_data is",type(my_data))

#6 Set DataType
marks={85,97,99,83,79,75}
print(marks)
print("Data type of marks is",type(marks))

#7 None DataType - No variable value add before 
response=None
print("Data type of response is",type(response))

user_input=input("are you agree with this? :")
if user_input=="yes":
    response="accepted"
else:
    response="rejected"

print(response)