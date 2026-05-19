marks=int(input("enter your marks:"))
if marks >= 90 and marks <= 100:
    print("grade:B")
elif marks >= 80 and marks <= 89:
    print("grade:C")
elif marks >= 70 and marks <= 79:
    print("grade:D")
elif marks >= 60 and marks <= 69:
    print("garde:E")
elif marks >= 50 and marks <= 59:
    print("grade:F")
elif marks >= 0 and marks <= 49:
    print("garde:F")
else:
    print("invalid marks")
