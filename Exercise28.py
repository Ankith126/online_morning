year_of_birth = int(input(""))
import datetime
current_year = datetime.datetime.now().year
age = current_year - year_of_birth
if age >= 16:
    print("you are eligible to vote:")
else:
    print("you are not elligible to vote yet:")
