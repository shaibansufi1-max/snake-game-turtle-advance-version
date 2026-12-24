
STARTING_POSITIONS = [(-250,250),(-260,0),(-280,0)]
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0
# STEPS = 5

from turtle import Turtle 
import time 
import random

class Esnake:
    def __init__(self):
        self.segments = []
        self.createSnake()
        self.head = self.segments[0]
        self.speed = 0

    def setSpeed(self, level):
        self.speed = min(3 + (level - 2) * 0.15, 12)  

    def createSnake(self):
        for position in STARTING_POSITIONS:
            self.addSegment(position)
            
    def addSegment(self,position):
        new_segment = Turtle("square")
        new_segment.shapesize(stretch_wid=0.5,stretch_len=0.5)
        new_segment.color("red")
        new_segment.penup()
        new_segment.speed("fastest")
        new_segment.goto(position)

        self.segments.append(new_segment)



    def extent(self):
        self.addSegment(self.segments[-1].position())
        # print("Snake length:", len(self.segments))

    def move(self):
        for segment_num in range(len(self.segments)-1,0,-1):
            new_x = self.segments[segment_num-1].xcor()
            new_y = self.segments[segment_num-1].ycor()
            self.segments[segment_num].goto(new_x,new_y)
        
        self.head.forward(self.speed)

    
    def follow(self, player):
        dx = player.segments[-1].xcor() - self.head.xcor()
        dy = player.segments[-1].ycor() - self.head.ycor()

        current_direction = self.head.heading()

        if abs(dx) > abs(dy):
            if dx > 0 and current_direction != LEFT:
                self.head.setheading(RIGHT)
            elif dx < 0 and current_direction != RIGHT:
                self.head.setheading(LEFT)

        else:
            if dy > 0 and current_direction != DOWN:
                self.head.setheading(UP)
            elif dy < 0 and current_direction != UP:
                self.head.setheading(DOWN)

    def checkBoundry(self):
        x = self.head.xcor()
        y = self.head.ycor()
        direction = self.head.heading()

        if x >= 380 and direction == RIGHT:
            self.head.setheading(UP if y <=280 else DOWN)

        if x <= -380 and direction == LEFT:
            self.head.setheading(UP if y <=280 else DOWN)

        if y >= 280 and direction == UP:
            self.head.setheading(RIGHT if x <=380 else LEFT)

        if y <= -280 and direction == DOWN:
            self.head.setheading(RIGHT if x <=380 else LEFT)

    def generateCor(self):
            random_x = random.randint(-370,370)
            random_y = random.randint(-270,270)
            return random_x,random_y

    def hideSnake(self):
        for segment in self.segments:
            segment.hideturtle()

    def showSnake(self):
        for segment in self.segments:
            segment.showturtle()