n1 = int(input(""))
n2 = int(input(""))
n3 = int(input(""))
if n1 <= n2 and n1 <= n3:
    if n2 <= n3:
        print("ascending order:", n1, n2, n3)
    else:
        print("ascending oreder:", n1, n3, n2)
elif n2 <= n1 and n2 <=3:
    if n1 <= n3:
       print("ascending order:", n2 , n1, n3)
    else:
        print("ascending order:", n2, n3, n1)
else:
    if n1 <= n2:
        print("ascending order:", n3, n1, n2)
    else:
        print("ascending order:", n3, n2, n1)
