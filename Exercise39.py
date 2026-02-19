n = 1
while n <= 100:
    if n <= 50:
        if n % 2 == 0:
            print("Even:", n)
    else:
        if n % 2 != 0:
            print("odd:", n)
    n += 1
