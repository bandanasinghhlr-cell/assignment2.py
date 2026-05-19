num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

# Store numbers in a list
numbers = [num1, num2, num3]

# Sort the list
numbers.sort()

# Middle number will be at index 1
middle = numbers[1]

# Display result
print("Middle number is:", middle)
