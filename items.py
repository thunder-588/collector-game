from turtle import Turtle
import time
import random
class Item(Turtle):
    def __init__(self):
        super().__init__()
        self.items = ['circle','turtle','square','triangle','arrow']
        self.colors = ["red", "blue", "green",'white', "yellow", "purple", "orange", "pink", "brown", "Gold", "cyan"]
        self.hideturtle()
        self.shapesize(random.randint(1,3))
        self.shape(random.choice(self.items))
        self.color(random.choice(self.colors))
        self.penup()
        self.hideturtle()
        self.x_valiu = random.randint(-950,950)
        self.goto(self.x_valiu,580)
        self.setheading(270)
        self.showturtle()
    
    def moving(self,step):
        self.forward(18)
        time.sleep(step)