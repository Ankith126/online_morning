n = int(input(""))
if number < 2:
    is_prime = False
else:
    is_prime = True
        for i in range(2,int(number ** 0.5) + 1):
            if n % i == 0:
                is_prime = False
                break
if is_prime:
    print(n, "is a prime number")
else::
    print(n, "is not a prime number")
