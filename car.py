brand = input("Enter car brand: ")
price = float(input("Enter car price in lakh: "))

tax = 0

# Calculate tax based on brand and price
if brand.lower() == "mahindra" and 7 <= price <= 10:
    tax = price * 0.05

elif brand.lower() == "audi" and 10 <= price <= 15:
    tax = price * 0.10

elif brand.lower() == "jaguar" and 15 <= price <= 20:
    tax = price * 0.25

elif brand.lower() == "mercedes" and 20 <= price <= 25:
    tax = price * 0.30

else:
    print("No tax rule available for this car brand or price range.")

# Display tax if applicable
if tax > 0:
    print("Calculated Tax:", tax, "lakh")
