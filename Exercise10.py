side_a = int(input("enter the length of side a:"))
side_b = int(input("enter the length of side b:"))
side_c = int(input("enter the length of side c:"))
height = int(input("enter the height relative to side b:"))
perimeter = side_a + side_b + side_c
area = (side_b * height) / 2
print("perimeter of the triangle:", perimeter)
print("area of the triangle:", area)
