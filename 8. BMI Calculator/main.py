# Here we are creating BMI calculator

Weight = input("Please Enter your Weight in kg :-\n")
Height = input("Please Enter your Height in m :-\n")

# BMI FORMULA IS:-
# BMI =  Weight / Height**2

BMI = float(Weight)/float(Height) ** 2
bmi = str(float(BMI))
print("Your BMI range is = " + bmi)

if BMI <= 18.5:
    print("You are in Under Weight Range")
elif BMI <= 24.9:
    print("You are in Normal Range")
elif BMI <= 29.9:
    print("You are in Over Weight Range")
elif BMI <= 34.9:
    print("You are in Obesity (CLASS I) Range")
elif BMI <= 39.9:
    print("You are in Obesity (CLASS II) Range")
else:
    print("You are in Extreme Obesity Range")
