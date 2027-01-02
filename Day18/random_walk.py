from turtle import Turtle
from turtle import Screen
import random
import shape_helper


to = Turtle()
to.speed(1)
for i in range(100):
    to.forward(5)
    to.right(random.choice(compass))
    to.forward(5)
    to.colour(random.choice(colour))