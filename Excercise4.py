import math
n1 = int(input("enter the number:"))
n2 = int(input("enter the number:"))
n3 = int(input("enter the number:"))
product = n1 * n2 * n3
geometric_mean = math.pow(product, 1 / 3)
print("Geometric mean:", geometric_mean)
