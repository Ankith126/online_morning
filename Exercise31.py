day = input(""))
day = day.lower()
if day == "saturday" or day ++ "sunday":
    result = "weekend day"
else:
    result = "weekday"
print(f"{day.capitalize()} is a{result}.")
    
