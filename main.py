from turtle import Screen, Turtle
from paddle import Paddle
from ball import Ball
from label import Label

# ---------------------- VARIABLES -----------------------
screen = Screen()
screen.bgcolor("black")
screen.tracer(0)

AI_ERROR = 20
WINDOW_HALF_HEIGHT = screen.window_height() // 2
WINDOW_HALF_WIDTH = screen.window_width() // 2
MAX_SCORE = 3

player_score = 0
computer_score = 0

player = Paddle(-screen.window_width()//2 + 30)
computer = Paddle(screen.window_width()//2 - 30)
ball = Ball()
player_score_label = Label(computer_score, -40, WINDOW_HALF_HEIGHT - 80)
computer_score_label = Label(player_score, 40, WINDOW_HALF_HEIGHT - 80)

# ---------------------- MOVEMENT EVENTS ----------------------
move_up_pressed = False
move_down_pressed = False

def press_w():
    global move_up_pressed
    move_up_pressed = True

def release_w():
    global move_up_pressed
    move_up_pressed = False

def press_s():
    global move_down_pressed
    move_down_pressed = True

def release_s():
    global move_down_pressed
    move_down_pressed = False

screen.listen()
screen.onkeypress(press_w, "w")
screen.onkeyrelease(release_w, "w")
screen.onkeypress(press_s, "s")
screen.onkeyrelease(release_s, "s")

# ---------------------- GAME ----------------------
def game_loop():
    global computer_score
    global player_score

    # Player Movement
    if move_up_pressed and WINDOW_HALF_HEIGHT > player.ycor() + 30:
        player.move_up()
    elif move_down_pressed and -WINDOW_HALF_HEIGHT < player.ycor() - 30:
        player.move_down()

    # Ball Movement
    ball.move()
    if ball.ycor() + 5 > WINDOW_HALF_HEIGHT or ball.ycor() - 5 < -WINDOW_HALF_HEIGHT:
        ball.dy *= -1
        ball.speed += 0.1

    if (ball.check_collision(player) and ball.dx < 0) or (ball.check_collision(computer) and ball.dx > 0):
        ball.dx *= -1
        ball.speed += 0.1

    # Computer Paddle Movement
    if ball.dx > 0:
        if ball.ycor() > computer.ycor() + 10:
            computer.move_up()
        elif ball.ycor() < computer.ycor() - 10:
            computer.move_down()

    # Goal Scored
    if ball.xcor() > WINDOW_HALF_WIDTH or ball.xcor() < -WINDOW_HALF_WIDTH:
        if ball.xcor() < 0:
            computer_score += 1
            computer_score_label.update(computer_score)
        else:
            player_score += 1
            player_score_label.update(player_score)

        ball.reset()
        screen.update()
        screen.ontimer(fun=ball.resume, t=1000)

    # Game Over
    if player_score >= MAX_SCORE:
        Label("You Won", 0, 0)
        return
    elif computer_score >= MAX_SCORE:
        Label("You Lost", 0, 0)
        return

    screen.update()
    screen.ontimer(game_loop, 16)


screen.update()
screen.ontimer(fun=game_loop, t=1000)
screen.exitonclick()
