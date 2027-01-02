from turtle import Turtle
from turtle import Screen

def sides(angle):
    circ = 360
    turn = circ/angle
    return turn

tim = Turtle()
side = 3
for i in range(10):
    for _ in range(1):
        tim.forward(100)
        tim.right(sides(side))
    side += i