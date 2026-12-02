import colorgram
from turtle import Turtle,Screen
import  turtle
import random
# rgb_colors = []
# colors = colorgram.extract("image.jpg" , 30)
# for color in colors:
#     red = color.rgb.r
#     green = color.rgb.g
#     blue = color.rgb.b
#     color_rgb = (red,green,blue)
#     rgb_colors.append(color_rgb)
#
# print(rgb_colors)

colors_list = [(229, 228, 226), (225, 223, 224), (199, 175, 117), (125, 36, 24), (187, 158, 51), (170, 104, 56), (5, 57, 83), (222, 223, 226), (200, 216, 204), (108, 67, 85), (39, 36, 35), (86, 142, 59), (20, 122, 176), (110, 161, 175), (75, 39, 47), (9, 67, 47), (64, 153, 137), (133, 41, 43), (184, 98, 80), (179, 201, 186), (209, 200, 115), (179, 174, 177), (151, 176, 165), (93, 142, 156), (28, 80, 59), (194, 190, 192), (17, 78, 99), (212, 184, 174), (142, 117, 123), (175, 198, 204)]

timmy_the_turtle = Turtle()
timmy_the_turtle.shape("turtle")
timmy_the_turtle.speed("fastest")
turtle.colormode(255)

def go_to_next_line(turtle,gap):
    turtle.left(90)
    turtle.forward(gap)
    turtle.left(90)
    turtle.forward(gap * 10)
    turtle.left(180)

def draw_hirst_painting(turtle , size , gap):
    turtle.penup()
    turtle.setheading(225)
    turtle.forward(250)
    turtle.setheading(0)
    for i in range(100):
        if i % 10 == 0 and i != 0:
            go_to_next_line(turtle , gap)
        current_color = random.choice(colors_list)
        turtle.dot(size , current_color)
        turtle.forward(gap)
    turtle.hideturtle()

draw_hirst_painting(timmy_the_turtle , 20 , 50)

screen = Screen()
screen.exitonclick()