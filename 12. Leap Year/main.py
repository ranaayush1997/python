# Here we are checking if a particular year is Leap year or not .
# If year is divided by 400 with 0 as remainder then its Leap Year
# If year is not divided by 400 (next line)
# but year is divided by 4 with 0 as remainder and not divided by 100 then its Leap Year
x = int(input("Please Enter Year:-\n"))

if x % 400 == 0:
    print(f"YEAR {x} IS A LEAP YEAR AND A CENTURY YEAR .")
else:
    if x % 4 == 0 and x % 100 != 0:
        print(f"YEAR {x} IS A LEAP YEAR .")
    else:
        print(f"YEAR {x} IS NOT A LEAP YEAR .")

# A century year is a year which is fully divided by 400
