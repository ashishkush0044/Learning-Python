# Implicit Type Casting: Python automatically convert "data types"
'''
z1=4.6  #float
z2=5    #int
z3=z1+z2
print("Implicit type casting of z3 is : ",z3)
print("Type of z3 is :",type(z3))
'''
# Explicit Type Casting: We are forcefully convert to "datatypes"

#1. String to Integer:
'''
x="10"
print("type of x is :",type(x))
y=x+x
print("Addition of y is :",y)

z=int(x)   #type casting to int
print("type of z is :",type(z))
z1=z+z
print("Addition of z1 is :",z1)
'''
#2. Integer to String:
'''
num=100
print("type of num is :",type(num))
x1=num+num
print("Addition of num is :",x1)

y1="100"    #Type casting to str
print("Type of y1 is :",type(y1))
y2=y1+y1
print("Addition of y2 is :",y2)
'''
#3. Integer to Float:
'''
i=5
print("type of i is :",type(i))
i1=i+i
print("Addition of i1 is :",i1)

f=float(i)   #Type casting to float
print("Type of f is :",type(f))
f1=f+f
print("Addition of f1 is :",f1)
'''
#4. Float to Integer:
'''
f2=5.0
print("type of f2 is :",type(f2))
f3=f2+f2
print("Addition of f3 is :",f3)

n=int(f2)   #Type Casting to int
print("Type of n is :",type(n))
m=n+n
print("Addition of m is :",m)
'''
#5. String to Float:
'''
s="4"
print("Type of s is :",type(s))
s1=s+s
print("Addition of s1 is :",s1)

d=float(s)   #Type casting to float
print("type of d is :",type(d))
d1=d+d
print("Addition of d is :",d1)
'''
#6. Float to String:
'''
l=7.0
print("Type of l is :",type(l))
l1=l+l
print("Addition of l1 is :",l1)

t="7.0"
print("Type of t is :",type(t))
t1=t+t
print("Addition of t1 is :",t1)
'''
#7. Real life use case
age=int(input("Enter your age: "))
print(f"Your {age} is: {age+5}")