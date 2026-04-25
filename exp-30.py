Python 3.7.0 (v3.7.0:1bf9cc5093, Jun 27 2018, 04:06:47) [MSC v.1914 32 bit (Intel)] on win32
Type "copyright", "credits" or "license()" for more information.
>>> import turtle

# Create screen
screen = turtle.Screen()
screen.title("Wheel using Turtle")

# Create turtle object
t = turtle.Turtle()
t.speed(0)

# Draw outer circle (wheel rim)
t.penup()
t.goto(0, -100)
t.pendown()
t.circle(100)

# Draw spokes
t.penup()
t.goto(0, 0)
t.pendown()

for i in range(12):   # 12 spokes
    t.forward(100)
    t.backward(100)
    t.left(30)       # 360/12 = 30 degrees

# Hide turtle
t.hideturtle()

# Keep window open
turtle.done()
