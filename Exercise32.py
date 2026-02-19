height = int(input(""))
weight = int(input(""))
bmi = weight / (height ** 2)
if bmi < 18.5:
    category = "Underweight"
elif bmi < 25:
    category = "Normal Weight"
elif bmi < 30:
    category = "Overweight"
elif bmi < 35:
    category = "Obese"
else:
    category = "Severely obese"
print("your BMI is:", bmi)
print("category:", category)
