import random
from turtle import Turtle , Screen

is_user_bet = False
colors = ["red" , "orange","yellow" , "green" ,"blue", "purple"]

screen = Screen()
screen.setup(width=500,height=400)
user_turle_color =screen.textinput(title="Make your bet", prompt="Which turtle will win the race? Enter a color:")
user_turle_color = user_turle_color.lower()

turtles = []

def create_turtle(t_color , y_position):
    turtle = Turtle(shape="turtle")
    turtle.color(t_color)
    turtle.penup()
    turtle.goto(x=-230, y=y_position)
    return turtle

tim = create_turtle(user_turle_color,-70)
turtles.append(tim)

for color in colors:
    if user_turle_color == color:
        colors.remove(color)

for color in colors :
    if user_turle_color != color :
        turtle_instance = create_turtle(color , -40 + (colors.index(color)*30))
        turtles.append(turtle_instance)

if user_turle_color:
    is_user_bet = True

winner = False
while is_user_bet and (winner == False) :
    for turtle in turtles :
        if turtle.xcor() < 230:
            random_forward = random.randint(0,10)
            turtle.forward(random_forward)
        else:
            winner = turtle

winner_color = winner.color()[0]
if winner_color == user_turle_color :
    print(f"You've won! the winner turtle is {winner_color}")
else:
    print(f"You've lost! the winner turtle is {winner_color}")



screen.exitonclick()