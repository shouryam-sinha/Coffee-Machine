from coffee_req import MENU, resources
refund = False
money = 0  # Total profit of the machine

def money_calculator(a,b,c,d):
    # Calculates total money inserted by the customer
    # quarters=0.25, dimes=0.10, nickles=0.05, pennies=0.01
    total_money = a*0.25 + b*0.10 + c*0.05 + d*0.01
    return total_money

def resource_handler():
    # Checks if machine has enough ingredients to make the drink
    # If not, sets refund = True and notifies the customer
    global refund
    global Remaining_water
    global Remaining_milk
    global Remaining_coffee
    if MENU[Preference]["ingredients"].get("water",0) <= Remaining_water and MENU[Preference]["ingredients"].get("milk",0) <= Remaining_milk and MENU[Preference]["ingredients"].get("coffee",0) <= Remaining_coffee:
        print("Here is your coffee. ENJOY!!!")
    elif MENU[Preference]["ingredients"].get("water",0) > Remaining_water or MENU[Preference]["ingredients"].get("milk",0) > Remaining_milk or MENU[Preference]["ingredients"].get("coffee",0) > Remaining_coffee:
        print("Insufficient Ingredients. Comeback later.")
        print(f"Here is your refund of {Total_Payment}")
        refund = True

def Change_generator():
    # Returns change to customer if they overpaid
    change = round(Total_Payment - MENU[Preference]["cost"],2)
    if change > 0:
        print(f"Here is your change ${change}")

def report():
    # Prints current resource levels and total profit
    global Remaining_coffee
    global Remaining_water
    global Remaining_milk

    #Converting negative water, milk, coffee into zero.
    if Remaining_water*(-1)>0:
        Remaining_water = 0
    if Remaining_milk * (-1) > 0:
        Remaining_milk = 0
    if Remaining_coffee * (-1) > 0:
        Remaining_coffee = 0

    print(f"Water: {Remaining_water}")
    print(f"Milk: {Remaining_milk}")
    print(f"Coffee: {Remaining_coffee}")
    print(f"Money: {money}")

# THE CODE STARTS HERE (OTHER THAN THE FUNCTIONS)

# Initializing resources from coffee_req.py
Remaining_water = resources["water"]
Remaining_milk = resources["milk"]
Remaining_coffee = resources["coffee"]

while True:
    Preference = input("What would you like? (espresso/latte/cappuccino):").lower()

    # Turn off the machine
    if Preference == "off":
        print("The machine is off now")
        break

    # Print resource report
    if Preference == "report":
        report()
        continue

    wanna_buy = input(f"{Preference} would cost you {MENU[Preference]["cost"]}. Want to continue?(Yes/No) : ").lower()
    if wanna_buy == "yes":
        print("To proceed, please pay the money.")
        print("""For your info :
          quarters = $0.25
          dimes = $0.10
          nickles = $0.05
          pennies = $0.01""")

        #PAYMENT OF THE MONEY
        quaters = int(input("Number of quaters: "))
        dimes = int(input("Number of dimes: "))
        nickles = int(input("Number of nickles: "))
        pennies = int(input("Number of pennies: "))

        Total_Payment = money_calculator(quaters,dimes,nickles,pennies)

        # Refund if insufficient funds
        if Total_Payment < MENU[Preference]["cost"]:
            print("Insufficient funds paid, Here is your refund")
            print(f"Here is your refund of {Total_Payment}")
            continue
        print(f"You paid: {Total_Payment}")

        #To check if the ingredients are sufficient and if not then to issue a refund
        resource_handler()

        # STOCK OF ITEMS — deduct only if no refund
        if not refund:
            Remaining_water -= MENU[Preference]["ingredients"].get("water", 0)
            Remaining_milk -= MENU[Preference]["ingredients"].get("milk", 0)
            Remaining_coffee -= MENU[Preference]["ingredients"].get("coffee", 0)
            Change_generator()
            money += MENU[Preference]["cost"]

        # Reset refund flag for next customer
        refund = False

    elif wanna_buy == "no":
            continue
    else:
        print("Invalid input, please try again")