import coffeedata
MENU = coffeedata.CM_data # coffee menu
RESOURCES = coffeedata.CM_data["report"] # default value for resources
BALANCE = coffeedata.CM_data["report"]["money"] # coin values, in float (0.01, 0.05, 0.10, 0.25)
STOCK = True

# Resources Processing logic
def resources_processing(order):
    RESOURCES["milk"] -= order["milk_intake"] # real time update to resources
    RESOURCES["water"] -= order["water_intake"]
    RESOURCES["coffee"] -= order["coffee_intake"]
# resources expection handling per inventory item
    try:
        if RESOURCES["milk"] <= 0:
            STOCK = False
            raise coffeedata.Insufficient_resources("Milk Insufficent! cannot process order kindly restock")
        elif RESOURCES["water"] <= 0:
            STOCK = False
            raise coffeedata.Insufficient_resources("Water Insufficient! cannot process order kindly refill") 
        elif RESOURCES["coffee"] <= 0:
            STOCK = False
            raise coffeedata.Insufficient_resources("Coffee Insufficient to process order, kindly restock!")
        else:
            return ("Enjoy your hot Coffee! Pleaes come again")
    except coffeedata.Insufficient_resources as e:
            print(e) 

# Money and order processing
def process_order(price, order):
    # money def and calc
    Quarter =int(input("Enter the number of Quarters ")) * coffeedata.coin_data["Quarter"]
    Dime = int(input("Enter the number of Dime ")) * coffeedata.coin_data["Dime"]
    Nickel = int(input("Enter the number of Nickel ")) * coffeedata.coin_data["Nickel"]
    Penny = int(input("Enter the number of Penny ")) * coffeedata.coin_data["Penny"]
    total = int(Quarter + Dime + Nickel + Penny)# total
    # exception for price
    try:
        if total < price:
            raise coffeedata.Money_Error("Insufficient Money Provided! Please try again") # visited back exception handling 
#    global declaration for passing 
        global BALANCE
        global RESOURCES
        BALANCE += price # machine earnings from coffee
        change = total - price # order processing and left over change reversal
        order_status = resources_processing(order) # resources processing --- logic to return all the money if resource insufficient 
        if order_status == None: # in case processing fails 
             BALANCE -= price
             print(f"Order processing failed, please keep your balance $ {total}")
        else:
             print(f"your order is being processed \nCoffee price is ${price}\nhere's your change $ {change}")
        return order_status
    except coffeedata.Money_Error as e:
        print(e)

# REPEATED ORDER AND INCORRECT ORDER HANDLING
while STOCK == True:
    try:
        user_input = input("Please enter your choice of coffee \n 'Espresso', 'Latte', 'Cappuccino' ")
        if user_input not in (MENU.keys()):
            raise coffeedata.Incorrect_order("Oops! Incorrect Order, please try again.") 
        elif user_input == "report": # report logic
            ESOURCES["money"] = BALANCE # updating money balance in resource dictonary
            STOCK = False
            report = RESOURCES
            RESOURCES["money"] = BALANCE # updating money balance in resource dictonary
            print(report)
        elif user_input == "Balance":
             print(f"Total Balance in machine {BALANCE}")
        else: # none type fix for exception returns
            final = process_order(MENU[user_input]["price"], MENU[user_input]) # ACCESSING ORDER PRICE PASSING TO ORDER PROCESSING LOGIC
            if final == None:
                 STOCK = False
                 exit
            else:
                 print(final)
           # print(balance) - inital balance call to check the amount being added correctly to the variable
    except coffeedata.Incorrect_order as e:
                print(e)