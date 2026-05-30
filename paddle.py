from turtle import Turtle

SPEED = 10
PADDLE_STRETCH_HEIGHT = 3.5
PADDLE_STRETCH_WIDTH = 0.5

class Paddle(Turtle):

    def __init__(self, x_cor):
        super().__init__()
        self.color("white")
        self.speed(0)
        self.penup()
        self.shape("square")
        self.shapesize(stretch_wid=PADDLE_STRETCH_HEIGHT, stretch_len=PADDLE_STRETCH_WIDTH)
        self.setpos(x_cor, 0)
        self.height = PADDLE_STRETCH_HEIGHT * 20
        self.width = PADDLE_STRETCH_WIDTH * 20

    def move_up(self):
        self.sety(self.ycor() + SPEED)

    def move_down(self):
        self.sety(self.ycor() - SPEED)