age = int(input(""))
if age <= 16:
    print("you are unable to vote:")
elif age >= 18 and age <= 69:
    print("voting is obligatory for you:")
else:
    print("you are able to vote, but it is not obligatory:")
