# Input from user
experience = int(input("Enter years of experience: "))

# Check employee category and salary
if experience >= 10:
    salary = 80000
    print("Senior employee")
    
    if experience > 15:
        salary += 5000
        print("Experience exceeds 15 years. Bonus added.")
    
    print("Salary:", salary)

elif experience >= 5:
    salary = 50000
    print("Mid-level employee")
    print("Salary:", salary)

else:
    salary = 30000
    print("Junior employee")
    print("Salary:", salary)
    