import turtle
from turtle import Turtle
import random

turtle.colormode(255)
timmy_the_turtle = Turtle()
timmy_the_turtle.shape("turtle")
timmy_the_turtle.speed(10)

def create_random_rgb () :
    red = random.randint(0,255)
    green = random.randint(0,255)
    blue = random.randint(0,255)
    random_color = (red,green,blue)
    return random_color


def draw_circle (turtle, rotation_degree):
    for i in range(360 // rotation_degree):
        random_color = create_random_rgb()
        turtle.color(random_color)
        turtle.left(rotation_degree)
        turtle.circle(100)

draw_circle(timmy_the_turtle , 5)
