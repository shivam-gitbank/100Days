from turtle import Turtle
t1 = Turtle()
for steps in range(1000):
    for c in ('yellow', 'blue', 'green'):
        t1.color(c)
        t1.forward(steps)
        t1.right(110)