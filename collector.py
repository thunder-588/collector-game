from turtle import Turtle
class collector(Turtle):
    def __init__(self):
        super().__init__()
        self.color('white')
        self.shape('square')
        self.shapesize(1,10)
        self.penup()
        self.goto(0,-520)
    def left(self):
        self.backward(70)
    def right(self):
        self.forward(70)