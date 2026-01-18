import turtle

screen = turtle.Screen()
screen.bgcolor("lightyellow)

pen = turtle.Turtle()
pen.speed(3)


pen.color("blue", "cyan")
pen.begin_fill()
for i in range(3):
    pen.forward(100)
    pen.left(120)
pen.end_fill()


pen.penup()
pen.goto(-150, -50)
pen.color("green", "lightgreen")
pen.begin_fill()
for i in range(2):
    pen.forward(150)
    pen.left(90)
    pen.forward(80)
    pen.left(90)
pen.end_fill()


pen.penup()
pen.goto(150, -50)
pen.pendown()

pen.color("red", "pink")
pen.begin_fill()
for i in range(6):
    pen.forward(80)
    pen.left(60)
pen.end_fill()

turtle.done()
