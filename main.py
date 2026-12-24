from turtle import Turtle,Screen
from psnake import Psnake
from food import Food 
from scoreboard import ScoreBoard
import time 
from esnake import Esnake
from vent import Vent

screen = Screen()
screen.setup(width=800,height=600)
screen.title("Game")
screen.bgcolor("black")
screen.tracer(0)


psnake = Psnake()
food = Food()
vent = Vent()
scoreboard = ScoreBoard()
esnake = Esnake()
esnake.hideSnake()
    

screen.listen()

screen.onkey(psnake.up,"Up")
screen.onkey(psnake.down,"Down")
screen.onkey(psnake.left,"Left")
screen.onkey(psnake.right,"Right")

game_is_on = True
level = 1

while game_is_on:
    screen.update()
    time.sleep(0.1)
    psnake.setspeed(scoreboard.level)
    psnake.move()
    esnake.checkBoundry()
    
    if scoreboard.level >= 2:
        esnake.setSpeed(scoreboard.level)
        esnake.move()
        esnake.follow(psnake)
    

    # Food Collision
    if psnake.head.distance(food) < 25:
        scoreboard.updateScore()
        food.refresh()
        psnake.extent()
    
    # Level Difficulter  
    if scoreboard.level >level:
        level = scoreboard.level
        esnake.extent()
    if scoreboard.level >=2:
        esnake.showSnake()
    

    # On Level 100  
    if scoreboard.level == 100:
        scoreboard.gameOver()
        game_is_on = False 
        
        
    # Vent Collision Psnake
    if psnake.head.distance(vent) < 15:

        x,y = psnake.generateCor()
        vent.hideturtle()
        psnake.head.teleport(x,y)   
        x,y = vent.generateCor() 
        vent.goto(x,y)
        vent.showturtle()

    # Vent Collision Psnake
    if esnake.head.distance(vent) < 15:
    
            x,y = esnake.generateCor()
            vent.hideturtle()
            esnake.head.teleport(x,y)   
            x,y = vent.generateCor() 
            vent.goto(x,y)
            vent.showturtle()
           
        # time.sleep(30)
    
    # Wall Collision 
    if psnake.head.xcor() >= 380 or psnake.head.xcor() <= -380 or psnake.head.ycor() >= 280 or psnake.head.ycor() <= -280:
        scoreboard.gameOver()
        game_is_on = False


    # Esnake Collision
    for seg in psnake.segments[1:]:
        if esnake.head.distance(seg.position()) <10:
            scoreboard.gameOver()
            game_is_on = False
    
    # Esnake Collision
    for seg in esnake.segments[1:]:
        
        if psnake.head.distance(seg.position()) <10:
            seg.hideturtle()
            esnake.segments = esnake.segments[:2]
            scoreboard.score +=5
        
        
        
screen.exitonclick()
