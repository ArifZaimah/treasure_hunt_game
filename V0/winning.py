import turtle
import random
from helpers import *

# b = "on" 

def winnerB():
  #function that is called if Blue Turtle wins
  win = turtle.Turtle() 
  win.shape('turtle')
  win.penup() 
  win.hideturtle()
  win.goto(200, 200)
  win.write("Blue Turtle is the winner!!!!", align = "center", font=("Arial", 14, "bold"))
  win.goto(200, 120)
  win.write("Better luck next time Purple Turtle!", align = "center", font=("Arial", 14, "bold"))
  a = WinTurtles()
  # global b
  # b = "off" 
  for i in range(100):
    a.colors()
    a.stamp()
    a.forward(60)
    a.left(20)
    
def winnerP():
  #function that is called if Purple Turtle wins 
  win = turtle.Turtle() 
  win.shape('turtle')
  win.penup() 
  win.hideturtle()
  win.goto(200, 200)
  win.write("Purple Turtle is the winner!!!!", align = "center", font=("Arial", 14, "bold"))
  win.goto(200, 120)
  win.write("Better luck next time Blue Turtle!", align = "center", font=("Arial", 14, "bold"))
  a = WinTurtles()
  # global b 
  # b = "off" 
  for i in range(100):
    a.colors()
    a.stamp()
    a.forward(60)
    a.left(20)   
