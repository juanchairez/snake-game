from turtle import Turtle

MOVE_DISTANCE = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0

class Snake:
    def __init__(self):
        self.body = []
        self.create_snake()
        self.head = self.body[0]

    def create_snake(self):
        for i in range(3):
            square = Turtle(shape='square')
            square.penup()
            square.color('OliveDrab4')
            square.teleport(i * - 20, 0)
            square.speed(1)
            self.body.append(square)

    def move(self):
        for sqr_num in range(len(self.body) - 1, 0, -1):
            new_x = self.body[sqr_num - 1].xcor()
            new_y = self.body[sqr_num - 1].ycor()
            self.body[sqr_num].teleport(new_x, new_y)
        self.head.fd(MOVE_DISTANCE)

    def up(self):
        if self.head.heading() != DOWN:
            self.head.seth(UP)

    def down(self):
        if self.head.heading() != UP:
            self.head.seth(DOWN)

    def left(self):
        if self.head.heading() != RIGHT:
            self.head.seth(LEFT)

    def right(self):
        if self.head.heading() != LEFT:
            self.head.seth(RIGHT)

    def extend(self):
        square = Turtle(shape='square')
        square.penup()
        square.color('OliveDrab4')
        square.speed(1)
        square.goto(self.body[-1].position())
        self.body.append(square)

    def reset(self):
        for segments in self.body:
            segments.ht()
        self.body.clear()
        self.create_snake()
        self.head = self.body[0]