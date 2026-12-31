from turtle import Turtle
from turtle import Screen

ti = Turtle()
ti.speed(1)

def dots(turt):
    turt.forward(5)
    turt.penup() 
    turt.forward(5)
    turt.pendown()

for i in range(20):
    dots(ti)



        