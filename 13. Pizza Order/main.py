import time
print("!   HELLO WELCOME TO PIZZA-HOUSE   !")

Total_Bill = 0

pizza_size = input("Please Select Pizza Size ! \n S , M or L\n")

pizza_topping_pepperonis = input("Do you want Pepperonis As Topping ! \n Y or N\n")
pizza_topping_corn = input("Do you want Golden Corn As Topping ! \n Y or N\n")
pizza_topping_onion = input("Do you want Onion As Topping ! \n Y or N\n")
pizza_topping_tomato = input("Do you want Tomato As Topping ! \n Y or N\n")
pizza_topping_capsicum = input("Do you want Capsicum As Topping ! \n Y or N\n")
pizza_topping_cheese = input("Do you want Extra Cheese As Topping ! \n Y or N\n")

pizza_meal = input("How you want to have your MEAL ! \n Do you want to DINE-IN here OR \n Do you want to TAKE-AWAY\n "
                   "Please Press D for DINE-IN or Press T for TAKE-AWAY\n")

if pizza_size == "S" or "s":
    Total_Bill = 100
    print("You have Selected SMALL Size Pizza")
elif pizza_size == "M":
    Total_Bill = 150
    print("You have Selected MEDIUM Size Pizza")
elif pizza_size == "L":
    Total_Bill = 200
    print("You have Selected LARGE Size Pizza")

if pizza_topping_pepperonis == "Y":
    if pizza_size == "S":
        Total_Bill = Total_Bill + 20
    elif pizza_size == "M":
        Total_Bill = Total_Bill + 30
    elif pizza_size == "L":
        Total_Bill = Total_Bill + 40

if pizza_topping_corn == "Y":
    if pizza_size == "S":
        Total_Bill = Total_Bill + 30
    elif pizza_size == "M":
        Total_Bill = Total_Bill + 40
    elif pizza_size == "L":
        Total_Bill = Total_Bill + 50

if pizza_topping_onion == "Y":
    if pizza_size == "S":
        Total_Bill = Total_Bill + 20
    elif pizza_size == "M":
        Total_Bill = Total_Bill + 30
    elif pizza_size == "L":
        Total_Bill = Total_Bill + 40

if pizza_topping_tomato == "Y":
    if pizza_size == "S":
        Total_Bill = Total_Bill + 20
    elif pizza_size == "M":
        Total_Bill = Total_Bill + 30
    elif pizza_size == "L":
        Total_Bill = Total_Bill + 40

if pizza_topping_capsicum == "Y":
    if pizza_size == "S":
        Total_Bill = Total_Bill + 20
    elif pizza_size == "M":
        Total_Bill = Total_Bill + 30
    elif pizza_size == "L":
        Total_Bill = Total_Bill + 40

if pizza_topping_cheese == "Y":
    if pizza_size == "S":
        Total_Bill = Total_Bill + 40
    elif pizza_size == "M":
        Total_Bill = Total_Bill + 60
    elif pizza_size == "L":
        Total_Bill = Total_Bill + 80

if pizza_meal == "D":
    Total_Bill = Total_Bill + 50
    print("You Are DINING-IN")
elif pizza_meal == "T":
    Total_Bill = Total_Bill
    print("You Will be Taking Your Order")


print("PLEASE WAIT WHILE WE PREPARE YOUR ORDER:- ")
time.sleep(10)
print(f"Your Final Bill is : - Rs {Total_Bill}\n ENJOY YOUR MEAL")
