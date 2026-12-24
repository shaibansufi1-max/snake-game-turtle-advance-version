



STARTING_POSITIONS = [(0,0),(-20,0),(-40,0)]
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0
STEPS = 12

from turtle import Turtle
import random


class Psnake:
    def __init__(self):
        self.segments = []
        self.createSnake()
        self.head  = self.segments[0]
        self.speed = 0
    
    def createSnake(self):
        for position in STARTING_POSITIONS:
            self.addSegment(position)

    def addSegment(self,position):
        new_segment = Turtle("square")
        new_segment.shapesize(stretch_wid=0.5,stretch_len=0.5)
        new_segment.color("white")
        new_segment.penup()
        new_segment.goto(position)
        self.segments.append(new_segment)

    def extent(self):
        self.addSegment(self.segments[-1].position())

    def setspeed(self,level):
        self.speed = min(5 + (level - 1) * 0.1, 11)

    def move(self):
        for segment_num in range(len(self.segments)-1,0,-1):
            new_x = self.segments[segment_num-1].xcor()
            new_y = self.segments[segment_num-1].ycor()
            self.segments[segment_num].goto(new_x,new_y)

        self.head.forward(STEPS)

    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)

    def generateCor(self):
            random_x = random.randint(-370,370)
            random_y = random.randint(-270,270)
            return random_x,random_y    

    

    