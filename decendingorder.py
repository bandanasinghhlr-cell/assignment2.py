num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

# Store numbers in a list
numbers = [num1, num2, num3]

# Sort numbers in descending order
numbers.sort(reverse=True)

# Display result
print("Numbers in Descending Order:", numbers[0], numbers[1], numbers[2])