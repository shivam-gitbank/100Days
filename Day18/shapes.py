from turtle import Turtle
from turtle import Screen

def sides(angle):
    circ = 360
    turn = circ/angle
    return turn

tim = Turtle()
side = 3
for _ in range(10):
        for i in range(int(side + _)):
            tim.forward(100)
            tim.right(sides(int(side + _)))
        