base = int(input(""))
exponent = int(input(""))
result = 1
for _ in range(1, exponent + 1):
    result *= base
print("the result of", base, "raised to the power of", exponent, "is:", result)
