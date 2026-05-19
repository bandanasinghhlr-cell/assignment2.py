#calculate area of circle
radius=float(input("enter the radius of the circle:"))
if radius>0:
    area=3.14159*radius*radius
    print("area of the circle is:", area)
elif radius == 0:
    print("area of the circle is 0")
else:
    print("radius cannot be negative")
