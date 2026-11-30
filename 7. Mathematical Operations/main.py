# Here we are using all the MATHS Operators
a = int(input("Please Enter the value of a\n"))
b = int(input("Please Enter the value of b\n"))

# Addition OR SUM of Two Number
SUM = a+b
addition = str(SUM)
# Subtraction OR Difference of Two Number
SUB = a-b
subtraction = str(SUB)
# Multiplication of Two Number
MUL = a * b
multiplication = str(MUL)
# Division of Two Number
DIV = a/b
division = str(DIV)
# Exponential of Two Number
EXP = a**b
exponential = str(EXP)
# Floor Division of Two Number
# Floor Division is used to get Exact result in integer value even if value is in float datatype also
FLOOR_DIV = a // b
floor_division = str(FLOOR_DIV)

print("SUM of Two Number:-\n" + addition)
print("Difference of Two Number:-\n" + subtraction)
print("Multiplication of Two Number:-\n" + multiplication)
print("Division of Two Number:-\n" + division)
print("Exponential of Two Number:-\n" + exponential)
print("Floor Division of Two Number:-\n" + floor_division)

# Using round off Function
round_off = str(round(DIV))
print("Round of the Division of Two Number:-\n" + round_off)
# Using round off Function up to 2 decimal places
round_off1 = str(round(DIV, 2))
print("Round of the Division of Two Number up to 2 Decimal Places :-\n" + round_off1)
# Using round off Function up to 3 decimal places
round_off2 = str(round(DIV, 3))
print("Round of the Division of Two Number up to 3 Decimal Places:-\n" + round_off2)
