
import turtle


screen = turtle.Screen()
screen.bgcolor("white")
screen.title( "Logo")


def drawCircle(color,x,y):
    turtle.penup()
    
    turtle.color(color)
    turtle.goto(x,y)
    turtle.pendown()
    turtle.pensize(20)
    turtle.circle(50)

    
    
drawCircle("blue",-150,0)
drawCircle("yellow",-80,-40)
drawCircle("black",-10,0)
drawCircle("green",60,-40)
drawCircle("red",130,0)


turtle.done()