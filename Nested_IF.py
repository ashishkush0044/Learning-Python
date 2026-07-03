#1. ELIGIBLE FOR BANK LOAN :-

# Input - age>=18. otherwise not eligible then 
# input - salary>=30,000. otherwise not eligible.
'''
age=int(input("Enter Your Age : "))
if age>=18:
    salary=float(input("Enter Your Salary : "))
    if salary>=30000:
        print("Your are Eligible for loan.")
    else:
        print("You are not Eligible for loan because Your salary must be at least must 30000 to apply for loan.")
else:
    print("You are not Eligible for loan because Your age must be at least must 18 to apply for loan.")
'''
#2. EXAM GRADING SYSTEM :-

# input - marks
# if marks greater than equal to 90 then give grade - A++
# if marks greater than equal to 75 then give grade - A+
# if marks greater than equal to 60 then give grade - A
# if marks greater than equal to 45 then give grade - B+
# if marks greater than equal to 33 then give grade - B , otherwise give " YOU ARE FAIL"

marks=int(input("Enter Your Marks : "))
if marks>=90:
    print("Your Grade is : A++.")
else:
    if marks>=75:
        print("Your Grade is : A+")
    else:
        if marks>=60:
            print("Your Grade is : A")
        else:
            if marks>=45:
                print("Your Grade is : B+")
            else:
                if marks>=33:
                    print("Your Grade is : B")
                else:
                    print("YOU ARE FAIL")
                    