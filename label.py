from turtle import Turtle

class Label(Turtle):

    def __init__(self, text, x, y):
        super().__init__()
        self.hideturtle()
        self.setpos(x, y)
        self.color("white")
        self.write(text, align="center", font=("Courier", 45, "bold"))

    def update(self, text):
        self.clear()
        self.write(f"{text}", align="center", font=("Courier", 45, "bold"))