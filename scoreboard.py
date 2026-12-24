

ALINGMENT = "center"
FONT = ("Courier",14,"normal")
from turtle import Turtle


class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()

        self.score = 0
        self.level = 1
        self.hideturtle()
        self.color("white")
        self.penup()
        self.updateScore()


    def updateScore(self):
        self.clear()
        self.score +=1
        self.goto(0,250)
        self.write(f"Score: {self.score}",align= ALINGMENT,font=FONT)
        self.goto(0,270)
        self.write(f"Level: {self.level}",align=ALINGMENT,font=FONT)
        
        
        if self.score % 10 == 0 or self.score==0:
            self.updateLevel()
        
    def updateLevel(self):
            self.clear()
            self.goto(0,270)
            self.write(f"Level: {self.level}",align=ALINGMENT,font=FONT)
            self.goto(0,250)
            self.write(f"Score: {self.score}",align= ALINGMENT,font=FONT)
            self.level +=1

    def gameOver(self):
        self.goto(0,0)
        self.write("Game Over!",align= ALINGMENT,font=FONT)

    