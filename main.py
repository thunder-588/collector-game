#call methods
from turtle import Screen ,Turtle
from collector import collector
from items import Item
from scoreboard import Score
import time

#setup screen
screen = Screen()
screen.tracer(0)
screen.setup(2000,1200)
screen.bgcolor('black')

#call vareball
score = Score()
collector = collector()
step = 0.1
gab = 150
game_on = True

#main game
while game_on:
    screen.update()

#movinng command
    screen.listen()
    screen.onkey(collector.left, 'Left')
    screen.onkey(collector.right, 'Right')
    theitem = Item()
    shape = theitem.shape()
    color = theitem.pencolor()

#handling the stutment

#moving steps
    for _ in range(65):
        handle = theitem.ycor() <-500 and abs(theitem.xcor()-collector.xcor()) <=gab 
        theitem.moving(step)
        screen.update()
#take points
        if handle and shape  == 'turtle' and color =='white':
            score.final()
            game_on = False
            break
            theitem.hideturtle()
        elif handle and shape  == 'turtle':
            score.turtl()
            theitem.hideturtle()
            break
        elif handle and shape  == 'circle':
            score.circle()
            theitem.hideturtle()
            break
        elif handle and shape  == 'triangle':
            score.triangle()
            theitem.hideturtle()
            break
        elif handle and shape  == 'square':
            score.square()
            theitem.hideturtle()
            break
        elif handle and shape  == 'arrow':
            score.maines()
            theitem.hideturtle()
            break
#control the speed of move
    step *= .95
screen.exitonclick()