from turtle import Turtle
from turtle import Screen
from dots import dots_pattern # helper function 

ti = Turtle() # inital object
ti.speed(1) # speed 1 

#loop for dots
for i in range(20):
    dots_pattern(ti) # passing the object for dotted lines 



        