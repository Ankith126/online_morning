age1 = int(input(""))
age2 = int(input(""))
age3 = int(input(""))
legal_age_count = 0
if age1 >= 18:
    legal_age_count += 1
if age2 >= 18:
    legal_age_count += 1
if age3 >= 18:
    legal_age_count += 1
print("out of three people:", legal_age_count, " persons are of legal age:")
