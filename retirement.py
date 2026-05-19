#retirement age calculator
#ask user to enter their age 
age=int(input("enter your age: "))
#cal retirement age
retirement_age=65

if age< retirement_age:
    year_left = retirement_age - age 
    print("you have", year_left, "until retirement year left. ")
else:
    print("you have reached your retirement age.")
