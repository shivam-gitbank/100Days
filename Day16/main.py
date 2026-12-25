from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

coffee_menu = Menu()                        # instance from class - coffee_menu is object inheriting class Menu
maker = CoffeeMaker()                       # coffee maker object instance
money = MoneyMachine()                      # money Machine class object instance
can_make = True                             # default value

# While logic to keep on processing orders till resources deplete 
while can_make == True:
    order = input(f"Coffee choice --> {str(coffee_menu.get_items()).strip("/").replace("/", " , ")} ").lower()
    if order == "report":                                           # report printing logic
        maker.report()                                              # resources report
        money.report()                                              # money report (cash collected )
    else:                                                           # coffee maker logic
        order_details = coffee_menu.find_drink(order)               # variable can be accessed via . notation
        can_make = maker.is_resource_sufficient(order_details)      # checking resouces before processing order 
        if can_make == True:                                        # fetching resources before coffee can be made 
            money.make_payment(order_details.cost)                  # payment made
            maker.make_coffee(order_details)
        else:
            break                                                   # breaking out of for loop in case can make returns false 









