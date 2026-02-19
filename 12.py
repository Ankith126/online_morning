def compress_string(s):
    if not s:
        return " "
    compressed = " "
    i = 0
    while i< len(s):
        c = s[i]
        charcount = s[i+1]        
        i = i+2
        j = int(charcount)
        while j > 0:
            compressed = compressed + c
            j = j-1
        s_list = list(compressed)
    return s_list.sort()

s = input("Enter a string :: ")
print("UnCompressed String :: " + compress_string(s))
