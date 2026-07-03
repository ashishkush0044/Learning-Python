# Python Assignment: Use of input () Function 

# Part A: Basic Employee Data Entry 

# Write a Python program that asks the user to enter the following employee details: 
# • Name 
# • Employee ID 
# • Department 
# • Monthly Salary (in ₹) 
'''
name=input("Enter your name: ")
emp_ID=input("Enter Employee ID: ")
dep=input("Enter your Department: ")
salary=float(input("Enter your monthly salary (in ₹): "))

print("Employee Profile: ")
print("Name: ",name)
print("Employee ID: ",emp_ID)
print("Department: ",dep)
print("Monthly Salary: ",salary)
'''
# Part B: Salary Hike Calculator 

# Extend the above program to also ask: 
# • Hike Percentage (e.g., 10) 
'''
hike_percent=float(input("Enter your hike percentage: "))
sal=int(input("Enter your salary: ₹"))
new_salary=float(sal+(sal*hike_percent/100))

print(f"Expected Salary After {hike_percent} Hike: ₹{new_salary}")
'''
# Part C: Client Data Collection (for CRM entry) 

# Ask the user to enter: 
# • Client Name 
# • Project Name 
# • Project Budget 
# • Deadline (in DD/MM/YYYY format) 
'''
client_name=input("Enter your Name: ")
prj_name=input("Enter your project name: ")
prj_budget=float(input("Enter your project budget: "))
dead=input("Enter your dealine (in DD/MM/YYYY format): ")

print("Client Project Summary: ")
print("Client: ",client_name)
print("Project: ",prj_name)
print("Budget: ",prj_budget)
print("Deadline: ",dead)
'''
# Part D: Feedback Form Input 

# Ask the user to provide: 
# • Full Name 
# • Email 
# • Rate your training experience (out of 5) 
# • Write a short comment 

ful_name=input("Enter your full name: ")
email=input("Enter your gmail: ")
rat=float(input("Rate your training experience (out of 5): "))
comm=input("Write a short comment for this assignment: ")

print("Thank You, Satish Dhawale, for your feedback!")
print("Your Rating: ",rat)
print("Comment: ",comm)
