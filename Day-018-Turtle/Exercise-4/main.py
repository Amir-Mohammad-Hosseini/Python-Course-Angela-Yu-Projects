import turtle
from turtle import Turtle
import random


timmy_the_turtle = Turtle()
turtle.colormode(255)
timmy_the_turtle.shape("turtle")

def create_random_rgb () :
    red = random.randint(0,255)
    green = random.randint(0,255)
    blue = random.randint(0,255)
    random_color = (red,green,blue)
    return random_color

directions = [0 , 90 , 180 , 270]
def draw_random_walk (turtle):
    for i in range(50):
        color = create_random_rgb()
        turtle.color(color)
        random_direction = random.choice(directions)
        turtle.setheading(random_direction)
        turtle.forward(50)

timmy_the_turtle.pensize(15)
draw_random_walk(timmy_the_turtle)