from turtle import *
import turtle

tim = Turtle()
screen = Screen()
tim.pendown()
moving=False

def move_forward():
    global moving
    moving=True
    tim.forward(2)

def move_backward():
    global moving
    moving = True
    tim.back(2)

def stop():
    global moving
    moving=False

def clockwise():
    global moving
    moving =  True
    tim.right(2)

def counter_clockwise():
    global moving
    moving = True
    tim . left(2)

def clear():
    tim.clear()
    tim.penup()
    tim.home()
    tim.pendown()

screen.listen()
screen.onkeypress(fun=move_forward,key='w')
screen.onkeyrelease(fun=stop,key='w')

screen.onkeypress(fun=move_backward,key='s')
screen.onkeyrelease(fun=stop,key='s')

screen.onkeypress(clockwise,'d')
screen.onkeyrelease(stop,'d')

screen.onkeypress(counter_clockwise,'a')
screen.onkeyrelease(stop,'a')

screen.onkeypress(clear,'c')
screen.onkeyrelease(clear,'c')

turtle.done()