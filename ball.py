from turtle import Turtle
from random import choice, uniform

BASIC_SPEED = 8
BALL_SIZE = 0.5

class Ball(Turtle):

    def __init__(self):
        super().__init__()
        self.penup()
        self.color("white")
        self.shape("square")
        self.shapesize(BALL_SIZE)
        self.dx = choice([uniform(-0.8, -1), uniform(0.8, 1)])
        self.dy = 1
        self.radius = BALL_SIZE * 20
        self.speed = BASIC_SPEED

    def move(self):
        self.sety(self.ycor() + self.speed * self.dy)
        self.setx(self.xcor() + self.speed * self.dx)

    def check_collision(self, paddle):
        return (abs(self.ycor() - paddle.ycor()) < (paddle.height + self.radius) // 2 and
                abs(self.xcor() - paddle.xcor()) < (paddle.width + self.radius) // 2)

    def reset(self):
        self.speed = BASIC_SPEED
        self.setpos(0, 0)
        self.dx = 0
        self.dy = 0

    def resume(self):
        self.dx = choice([uniform(-0.8, -1), uniform(0.8, 1)])
        self.dy = 1