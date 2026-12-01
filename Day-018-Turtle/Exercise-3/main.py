import random
from turtle import Turtle
colors = ["CornflowerBlue", "DarkOrchid", "IndianRed", "DeepSkyBlue", "LightSeaGreen", "wheat", "SlateGray", "SeaGreen"]

timmy_the_turtle = Turtle()
timmy_the_turtle.shape("turtle")

def draw_polygon (turtle, edge_numbers):
    rotation_degree = 360 / edge_numbers
    for _ in range(edge_numbers):
        turtle.forward(100)
        turtle.right(rotation_degree)
        turtle.forward(100)

polygon_enge_number = 3
while polygon_enge_number < 11:
    timmy_the_turtle.color(random.choice(colors))
    draw_polygon(timmy_the_turtle , edge_numbers = polygon_enge_number)
    polygon_enge_number += 1

