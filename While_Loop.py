#1. Count from 1 to 5.
'''
i=1
while i<=5:
    print(i)
    i+=1
'''
#2. Password Retry System.
'''
password=" "
while password!="admin@123":
    password=input("Enter Your Password : ")
print("Login Seccesful.")
'''
#3. Recharge System.

recharge=50
while recharge>0:
    print(f"using internet...balance left {recharge}")
    recharge-=10
print("Internet disconnected. Please Recharge.")
