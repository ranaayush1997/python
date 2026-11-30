# Here we are defining the different datatypes
# There are generally 4 datatypes
# 1. STRING (can be anything in between "" whether number or alphabet)
# 2. INTEGER (digits only without "")
# 3. FLOAT (decimal values without "")
# 4. BOOLEAN (it can be only TRUE or FALSE )

# Here we will use Type() function to determine the datatypes

a = "hello1234"
b = 12345678
c = 123.5346
d = True
e = False

print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))

# converting one Datatype to another
name = "AAAJJNZHBDE"
age = 40

# if we print both and concatenate we will get error
# So we will be converting INTEGER Type to STRING Type so that we can print both the variables in single line

new_age = str(age)

print("Your Name is " + name + "And age is " + new_age)

# Here we can also use F-Strings which do not require any kind of datatype conversion to string for printing of statement
# We need to add f before "" and what we need to add in print statement in {}
print(f"value of a is {a},value of b is {b},Value of c is {c},value of d is {d}, value of e is {e}")
