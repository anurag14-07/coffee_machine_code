MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
    "money": 0,
}
condition = True
while condition == True :
    print("Welcome to the Coffee Machine App")
    user_oppenion = input("What would you like?(espresso/latte/cappuccino)")
    if user_oppenion == "espresso":
        if MENU["espresso"]["ingredients"]["water"] <= resources["water"]:
            if MENU["espresso"]["ingredients"]["coffee"] <= resources["coffee"]:
                print("please insert coins (1.5$)")
                quarters =int(input("how many quarters?"))
                dims =int(input("how many dims?"))
                nickels =int(input("how many nickels?"))
                pennies =int(input("how many pennies?"))
                user_coins = quarters * 0.25 + dims * 0.10 + nickels * 0.05 + pennies * 0.01
                if user_coins > MENU["espresso"]["cost"]:
                    print(f"Here is ${user_coins - MENU["espresso"]["cost"]} dollars in change")
                    resources["money"] += MENU["espresso"]["cost"]
                    resources["water"] -= MENU["espresso"]["ingredients"]["water"]
                    resources["coffee"] -= MENU["espresso"]["ingredients"]["coffee"]
                    print("Here is your espresso.Enjoy!")
                elif user_coins == MENU["espresso"]["cost"]:
                    resources["money"] += MENU["espresso"]["cost"]
                    resources["water"] -= MENU["espresso"]["ingredients"]["water"]
                    resources["coffee"] -= MENU["espresso"]["ingredients"]["coffee"]
                    print("Here is your espresso.Enjoy!")
                else:
                    print("Sorry,that's not enough money. Money $ refunded")
            else:
                print("Sorry there not enough coffee.")
        else:
            print("Sorry there not enough water.")
    elif user_oppenion == "latte":
        if MENU["latte"]["ingredients"]["water"] <= resources["water"]:
            if MENU["latte"]["ingredients"]["milk"] <= resources["milk"]:
                if MENU["latte"]["ingredients"]["coffee"] <= resources["coffee"]:
                    print("please insert coin (2.5$)")
                    quarters =int(input("how many quarters?"))
                    dims =int(input("how many dims?"))
                    nickels =int(input("how many nickels?"))
                    pennies =int(input("how many pennies?"))
                    user_coins = quarters * 0.25 + dims * 0.10 + nickels * 0.05 + pennies * 0.01
                    if user_coins > MENU["latte"]["cost"]:
                        print(f"Here is ${user_coins - MENU["latte"]["cost"]} dollars in change")
                        resources["money"] += MENU["latte"]["cost"]
                        resources["water"] -= MENU["latte"]["ingredients"]["water"]
                        resources["coffee"] -= MENU["latte"]["ingredients"]["coffee"]
                        resources["milk"] -= MENU["latte"]["ingredients"]["milk"]
                        print("Here is your latte.Enjoy!")
                    elif user_coins == MENU["latte"]["cost"]:
                        resources["money"] += MENU["latte"]["cost"]
                        resources["water"] -= MENU["latte"]["ingredients"]["water"]
                        resources["coffee"] -= MENU["latte"]["ingredients"]["coffee"]
                        resources["milk"] -= MENU["latte"]["ingredients"]["milk"]
                        print("Here is your latte.Enjoy!")
                    else:
                        print("Sorry,that's not enough money. Money $ refunded")
                else:
                    print("Sorry there not enough coffee.")
            else:
                print("Sorry there not enough milk.")
        else:
            print("Sorry there not enough water.")
    elif user_oppenion == "cappuccino":
        if MENU["cappuccino"]["ingredients"]["water"] <= resources["water"]:
            if MENU["cappuccino"]["ingredients"]["milk"] <= resources["milk"]:
                if MENU["cappuccino"]["ingredients"]["coffee"] <= resources["coffee"]:
                    print("please insert coin (3.0$)")
                    quarters =int(input("how many quarters?"))
                    dims =int(input("how many dims?"))
                    nickels =int(input("how many nickels?"))
                    pennies =int(input("how many pennies?"))
                    user_coins = quarters * 0.25 + dims * 0.10 + nickels * 0.05 + pennies * 0.01
                    if user_coins > MENU["cappuccino"]["cost"]:
                        print(f"Here is ${user_coins - MENU["cappuccino"]["cost"]} dollars in change")
                        resources["money"] += MENU["cappuccino"]["cost"]
                        resources["water"] -= MENU["cappuccino"]["ingredients"]["water"]
                        resources["coffee"] -= MENU["cappuccino"]["ingredients"]["coffee"]
                        resources["milk"] -= MENU["cappuccino"]["ingredients"]["milk"]
                        print("Here is your latte.Enjoy!")
                    elif user_coins == MENU["cappuccino"]["cost"]:
                        resources["money"] += MENU["cappuccino"]["cost"]
                        resources["water"] -= MENU["cappuccino"]["ingredients"]["water"]
                        resources["coffee"] -= MENU["cappuccino"]["ingredients"]["coffee"]
                        resources["milk"] -= MENU["cappuccino"]["ingredients"]["milk"]
                        print("Here is your cappuccino.Enjoy!")
                    else:
                        print("Sorry,that's not enough money. Money $ refunded")
                else:
                    print("Sorry,that's not enough coffee.")
            else:
                print("Sorry,that's not enough milk.")
        else:
            print("Sorry,that's not enough water.")
    elif user_oppenion == "report":
        print(f"Water: {resources["water"]}ml")
        print(f"Milk: {resources["milk"]}ml")
        print(f"Coffee: {resources["coffee"]}ml")
        print(f"Money: ${resources["money"]}")
    elif user_oppenion == "off":
        condition = False 