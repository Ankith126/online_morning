def compress_string(s):
    if not s:
        return " "
    compressed = " "
    for i in range(0, len(s)):
        c = s[i]
        charcount = s[i + 1]
        print(charcount)
       # j = int(charcount)
        # j > 0:
        #  compressed = compressed + c
         # j = j - 1
    return compressed
       
text = input("enter a string::")
print("compressed string::", compress_string(text))
