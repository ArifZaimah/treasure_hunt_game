import turtle 
import random 
import time

screen= turtle.Screen()
screen.setworldcoordinates(0,0,400,400)

#backgrounds available for the user to click through 
backgrounds = ['grass.png', 'ocean.png', 'sand2.png'] 
screen.bgpic(random.choice(backgrounds))

def clicky(x,y):
  #function used to allow user to change background by clicking on the screen
  screen.bgpic(random.choice(backgrounds))

def instructions(): 
  #sets up initial screen with game instructions 
  screen.bgcolor("light blue") 
  instructor = turtle.Turtle()
  instructor.penup()
  instructor.hideturtle()
  instructor.goto(200, 220)
  instructor.write("Two-Player Turtle Treasure Hunt!", align = "center", font=("Arial", 14, "bold"))
  instructor.goto(200,200)
  instructor.write("See who can find the hidden treasure first!", align = "center", font=("Arial", 10)) 
  instructor.goto(200, 180)
  instructor.write("You have 3 minutes, 180 seconds, to find the treasure.", align = "center", font=("Arial", 10)) 
  instructor.goto(200, 160)
  instructor.write("For extra fun, click the screen to change the background!", align = "center", font=("Arial", 10))
  time.sleep(5)
  instructor.clear() 
  
def menu(): 
  #creates menu bar at the top 
  menu = turtle.Turtle()
  menu.hideturtle()
  screen.tracer(0)
  menu.penup()
  menu.begin_fill() 
  menu.color("teal")
  menu.goto(0,400)
  menu.pendown()
  menu.goto(400,400)
  menu.goto(400, 340)
  menu.goto(0, 340)
  menu.goto(0, 400)
  menu.penup()
  menu.end_fill() 
  menu.color("white") 
  # menu.goto(15, 390)
  # menu.write("See who can find the hidden treasure first!") 
  menu.goto(10, 390)
  menu.write("Purple Turtle key controls:") 
  #controls for user 1: 
  menu.goto(155, 390)
  menu.write("Key movements:")
  menu.goto(275, 390)
  menu.write("Blue Turtle key controls:")
  #Purple Turtle (user 2) keys 
  squareBox(40, 380, "W")
  squareBox(40, 360, "S") 
  squareBox(60, 370, "D")
  squareBox(20, 370, "A")
  
  #key movements
  squareBox(180, 380, "▲")
  squareBox(180, 360, "▼") 
  squareBox(200, 370, "►")
  squareBox(160, 370, "◄")
  
  #Blue Turtle (user 1) keys 
  squareBox(320, 380, "I")
  squareBox(320, 360, "K") 
  squareBox(340, 370, "L")
  squareBox(300, 370, "J")
  screen.tracer(1)
  
def squareBox(x,y,key):
  #creates individual keys used in menu bar/instructions 
  screen.tracer(0)
  box = turtle.Turtle()
  # box.color("white")
  box.hideturtle() 
  box.penup() 
  box.goto(x,y)
  box.pendown()
  box.seth(0)
  box.forward(15)
  box.right(90)
  box.forward(15)
  box.right(90)
  box.forward(15) 
  box.right(90)
  box.forward(15)
  box.penup()
  box.goto(x + 4, y - 11)
  box.write(key) 
  screen.tracer(1)
