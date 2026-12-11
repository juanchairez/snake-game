from turtle import Screen
import time
from snake import Snake
from food import Food
from scoreboard import Scoreboard
from square_board import SquareBoard

screen = Screen()
screen.setup(width = 640, height = 640)
screen.bgcolor('DarkOliveGreen3')
screen.title('My Snake Game')
screen.tracer(0)

board = SquareBoard()
snake = Snake()
food = Food()
scoreboard = Scoreboard()
scoreboard.display()

screen.listen()
screen.onkey(snake.up,'Up')
screen.onkey(snake.down,'Down')
screen.onkey(snake.left,'Left')
screen.onkey(snake.right,'Right')

game_is_on = True

while game_is_on:
    screen.update()
    time.sleep(0.15)
    snake.move()

    #Detect collision with food
    if snake.head.distance(food) < 15:
        food.random_position()
        scoreboard.display()
        snake.extend()
        for segment in snake.body[1:]:
            while segment.distance(food) < 20:
                food.random_position()

    #Detect collision with wall
    if snake.head.xcor() > 281 or snake.head.xcor() < -281 or snake.head.ycor() > 281 or snake.head.ycor() < -281:
        scoreboard.reset()
        snake.reset()

    #Detect collision with tail
    for segment in snake.body[1:]:
        if segment.distance(snake.head) < 10:
            scoreboard.reset()
            snake.reset()

screen.exitonclick()