from coffee_req import MENU, resources
refund = False


def money_calculator(a,b,c,d):
    total_money = a*0.25 + b*0.10 + c*0.05 + d*0.01
    return total_money

def resource_handler():
    # "water": 300,
    # "milk": 200,
    # "coffee": 100,
    global refund
    if MENU[Preference]["ingredients"]["water"] <= resources["water"] and MENU[Preference]["ingredients"]["milk"] <= resources["milk"] and MENU[Preference]["ingredients"]["coffee"] <= resources["coffee"]:
        print("Here is your coffee. ENJOY!!!")
    elif MENU[Preference]["ingredients"]["water"] > resources["water"] and MENU[Preference]["ingredients"]["milk"] > resources["milk"] and MENU[Preference]["ingredients"]["coffee"] > resources["coffee"]:
        print("Insufficient Ingredients. Comeback later.")
        print(f"Here is your refund of {Total_Payment}")
        refund = True
def Change_generator():
    if MENU[Preference]["cost"] < Total_Payment:
        if refund == False:
            print(f"Here is your change {Total_Payment - MENU[Preference]["cost"]}")
    elif MENU[Preference]["cost"] > Total_Payment:

        print(f"Insufficient funds paid, please pay {MENU[Preference]["cost"] - Total_Payment}")

def report():
    global Remaining_coffee
    global Remaining_water
    global Remaining_milk
    print(f"Water: {Remaining_water}")
    print(f"Milk: {Remaining_milk}")
    print(f"Coffee: {Remaining_coffee}")


#hsjhd


Remaining_water = resources["water"]
Remaining_milk = resources["milk"]
Remaining_coffee = resources["coffee"]
while True:
    Preference = input("What would you like? (espresso/latte/cappuccino):").lower()
    if Preference == "off":
        print("The machine is off now")
        break
    if Preference == "report":
        report()
        continue

    wanna_buy = input(f"It would cost you {MENU[Preference]["cost"]}. Want to continue?(Yes/No) : ").lower()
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


        Total_Payment =money_calculator(quaters,dimes,nickles,pennies)
        if Total_Payment < MENU[Preference]["cost"]:
            print("Insufficient funds paid, Here is your refund")
            print(f"Here is your refund of {Total_Payment}")
            continue
        print(f"You paid: {Total_Payment}")

        #To check if the ingredients are sufficeint and if not then to issue a refund

        resource_handler()

        # STOCK OF ITEMS
        Remaining_water = Remaining_water - MENU[Preference]["ingredients"]["water"]
        Remaining_milk = Remaining_milk - MENU[Preference]["ingredients"]["milk"]
        Remaining_coffee = Remaining_coffee - MENU[Preference]["ingredients"]["coffee"]
          #To return the change to the customer or to ask to pay more

        Change_generator()
    elif wanna_buy == "no":
            continue
    else:
        print("Invalid input, please try again")