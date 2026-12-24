


from turtle import Turtle 
import random


class Vent(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.shapesize(stretch_wid = 1,stretch_len=1)
        self.penup()
        self.speed("fastest")
        x,y = self.generateCor()
        self.goto(x,y)
        
        
    def generateCor(self):
        random_x = random.randint(-350,350)
        random_y = random.randint(-25,250)
        return random_x,random_y