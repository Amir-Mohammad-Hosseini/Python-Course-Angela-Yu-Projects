from turtle import Turtle

timmy_the_turtle = Turtle()

def draw_dashed_line(turtle):
    for _ in range(50):
        turtle.pendown()
        turtle.forward(10)

        turtle.penup()
        turtle.forward(10)
draw_dashed_line(timmy_the_turtle)