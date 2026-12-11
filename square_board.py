from turtle import Turtle

class SquareBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.ht()
        self.pencolor('OliveDrab4')
        self.pensize(5)
        self.teleport(-290, 290)
        self.goto(290, 290)
        self.goto(290, -290)
        self.goto(-290, -290)
        self.goto(-290, 290)