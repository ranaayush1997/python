# Here we are creating a small application/tool/calculator
# Which will tell about no of days, week and month left in our life
# Lets take max value to 90 years that a human can live
# In this case we are taking 1 year =365 days/52 week/12 months

age = int(input("PLEASE ENTER YOUR AGE IN YEARS :-\n"))
Age = 90 - age
days = Age*365
weeks = Age*52
months = Age*12

print(f" You Have {days} Days OR \n You Have {weeks} Weeks OR \n You Have {months} Months \n Left in Your life")
print(' \U0001F409')

