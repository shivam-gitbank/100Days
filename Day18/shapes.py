from turtle import Turtle
from turtle import Screen
from shape_helper import *                            # Helper function to calculate angle for turning
import random                                         # Random to help with colour function 

tim = Turtle()
side = 3
for _ in range(10): # jeep going till decagon
        for i in range(int(side + _)):                      # repeat till the side of shape reaches (inner loop for drawing)
            tim.forward(100)                                # moving forward as per question requirement
            tim.right(sides(int(side + _)))                 #call to the hH1 fuction
    tim.color(random.choice(colour))                        # to change the colour per shape