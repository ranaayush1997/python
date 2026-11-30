import sys

# Here we will be printing length of the string while taking input from user
Name = input("Please Enter your First Name :-\n")

print(Name + "\nLength of the Name is : -")
print(len(Name))

# Here we are getting size of string in bytes
# For this we have imported Sys Lib Module
print(sys.getsizeof(Name))
