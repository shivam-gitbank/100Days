from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

coffee_menu = Menu()
maker = CoffeeMaker()
money = MoneyMachine()

order= input(f"Coffee choice {str(coffee_menu.get_items()).replace("/", " , ")}")






