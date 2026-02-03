from turtle import Turtle
class Score (Turtle):
    def __init__(self):
        super().__init__()
        self.color('white')
        self.score = 0
        self.penup()
        self.hideturtle()
        self.goto(0,500)
        self.scoreboard()
    def scoreboard(self):
        self.clear()
        self.write(f'score {self.score}' ,align = 'center', font=('Arial',14,'normal'))
    def circle(self):
        self.score+=2
        self.scoreboard()
    def square(self):
        self.score+=3
        self.scoreboard()
    def triangle(self):
        self.score+=1 
        self.scoreboard()
    def turtl(self):
        self.score+=5
        self.scoreboard()
    def maines(self):
        self.score =0
        self.scoreboard()
    def final(self):
        self.clear()
        self.goto(0,45)
        self.write(f'GAME OVER' ,align = 'center', font=('Arial',20,'normal'))
        self.goto(0,-45)
        self.write(f' final score is {self.score}' ,align = 'center', font=('Arial',20,'normal'))

    
    
    
    
    
    