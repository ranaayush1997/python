import time
import random
names = input("Enter the Names to be Entered in Lucky Wheel:- \n")
name_list = names.split(", ")
print(f"Names Added in the List of Lucky Wheel\n{name_list}")
no_of_person = len(name_list)
print(f"Length of the List is :-\n{no_of_person}")

random_person = random.randint(0, no_of_person-1)
random_name = name_list[random_person]
print("WINNER OF THE LUCKY WHEEL IS:-   \n")
time.sleep(10)
print(f"{random_name} is the WINNER !!!!!!")
