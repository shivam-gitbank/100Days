from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

coffee_menu = Menu() # instance from class - coffee_menu is object inheriting class Menu
maker = CoffeeMaker()
money = MoneyMachine()
can_make = True

while can_make == True:
    order = input(f"Coffee choice --> {str(coffee_menu.get_items()).strip("/").replace("/", " , ")} ").lower()
    resources = maker.report()
    order_details = coffee_menu.find_drink(order) # variable can be accessed via . notation
    can_make = maker.is_resource_sufficient(order_details)
    if can_make == True:
        money.make_payment(order_details.cost) # payment made
        maker.make_coffee(order_details)
    else:
        break



#pending tasks - coffee maker logic implementation
# report implementaiton for money and coffee resources
# making the code repeateable till resources are depleted(while loop)







