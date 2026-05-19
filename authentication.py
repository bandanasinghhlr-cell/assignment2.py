valid_username = "user1"
valid_password = "pass@123"

# Take input from user
username = input("Enter your username: ")
password = input("Enter your password: ")

# Check username and password
if username == valid_username and password == valid_password:
    print("Authentication successful.")
else:
    print("authentication failed")