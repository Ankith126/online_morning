A = int(input(""))
B = int(input(""))
start = min(A,B)
end = max(A,B)
for num in range(start, end + 1):
    print(num, end = "")
prnt()
