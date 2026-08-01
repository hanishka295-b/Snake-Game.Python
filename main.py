# Snake Game project
from turtle import Screen
import time
from snake import Snake
from food import Food
from scoreboard import Scoreboard
screen=Screen()
screen.setup(600,600)
screen.bgcolor("black")
screen.title("Nostalgic Snake Game")
screen.tracer(0)
snake=Snake()
food=Food()
scoreboard=Scoreboard()
screen.listen()
screen.onkey(snake.move_up,"w")
screen.onkey(snake.move_down,"s")
screen.onkey(snake.move_left,"a")
screen.onkey(snake.move_right,"d")
is_game_on=True
while is_game_on:
    screen.update()
    time.sleep(0.1)
    snake.move()
    if snake.segments[0].distance(food)<15:
        food.refresh()
        snake.extend()
        scoreboard.increase_score()
    if snake.segments[0].xcor()<-300 or snake.segments[0].xcor()>290 or snake.segments[0].ycor()>300 or snake.segments[0].ycor()<-290:
        scoreboard.reset()
        snake.reset()
    for segment in snake.segments[1:]:
        if snake.segments[0].distance(segment)<10:
            scoreboard.reset()
            snake.reset()
screen.exitonclick()