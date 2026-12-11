from turtle import Turtle
from random import randint


class Food(Turtle):
    def __init__(self):
        super().__init__(shape = 'circle')
        self.color('OliveDrab4')
        self.penup()
        self.shapesize(stretch_wid = 0.5, stretch_len = 0.5)
        self.speed(0)
        self.random_position()

    def random_position(self):
        ran_x = randint(-13, 13) * 20
        ran_y = randint(-13, 13) * 20
        self.teleport(ran_x, ran_y)






