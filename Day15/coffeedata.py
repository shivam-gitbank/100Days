# used Dictionary of dictonaries, earlier was a list containing dictoary but due to indexing it was a bit tricky to search through the orders
CM_data = {
"Espresso": {
"water_intake": 50,
"milk_intake": 0,
"coffee_intake": 18,
"price": 1.50
},

"Latte": {
"water_intake": 200,
"milk_intake": 150,
"coffee_intake": 24,
"price": 2.50
},

"Cappuccino": {
"water_intake": 250,
"milk_intake": 100,
"coffee_intake": 24,
"price": 3.00
},

"report" :{"milk": 1000,
"water": 2000,
"coffee": 300 ,
"money": 0.00,},

"Balance": 0 #to accomodate balance input in coffee machine
}

coin_data = {"Penny": 0.01, "Nickel": 0.05, "Dime" : 0.10, "Quarter": 0.25}

#exception class before day 18 - 
class Incorrect_order(Exception):
    pass

class Insufficient_resources(Exception):
    pass

class Money_Error(Exception):
    pass