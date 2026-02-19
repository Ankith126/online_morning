side1 = int(input(""))
side2 = int(input(""))
side3 = int(input(""))
if side1 + side2 > side3 and side2 + side3 > side1 and side1 + side3 > side2:
    print("three sides can form a triangle:")
else:
    print("three sides cannot form a triangle")
