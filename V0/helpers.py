import turtle
import random 
import time 

screen = turtle.Screen()

class Users(turtle.Turtle):
  #creates user turtles and sets them up on the game screen 
  def __init__(self, x, y, insert_color):
    turtle.Turtle.__init__(self) 
    self.shape('turtle')
    self.hideturtle()
    self.penup() 
    self.goto(x,y)
    self.color(insert_color)
    self.showturtle()
    self.seth(90)
    self.showturtle()

class WinTurtles(turtle.Turtle):
  #creates turtle used in win circle displayed if a user wins 
  def __init__(self):
    turtle.Turtle.__init__(self)
    self.shape('turtle')
    self.penup()
    self.goto(180,0)
    self.showturtle() 
  def colors(self):
    colorlist = ['light blue', 'light green', 'magenta', 'light yellow', 'pink', 'medium purple'] 
    self.color(random.choice(colorlist))
    
class Treasure(turtle.Turtle):
  #creates turtle that creates treasure, hides, treasure, and reveals treasure
  def __init__(self, x=0, y =0):
    turtle.Turtle.__init__(self) 
    self.shape("treasure") 
    self.hideturtle() 
    self.speed(0) 
    self.penup() 
    treasure_x = random.randint(0, 400)
    treasure_y = random.randint(0, 350)
    self.setpos(treasure_x, treasure_y)
    self.hit = False 
  def place(self, x,y):
    self.setpos(x,y)
  def intersect(self, object):
    xbounds=(self.xcor()-15, self.xcor() +15)
    ybounds=(self.ycor()-15, self.ycor() + 15) 
    x,y=object.pos()
    check_x=x>min(xbounds) and x<max(xbounds)
    check_y = y > min(ybounds) and y < max (ybounds)
    if (check_x and check_y):
      return True
    else:
      return False
  def foundTreasure(self):
    self.showturtle() 
    treasureColors = ["red", "gold", "navy"] 
    for i in range(55):
      self.color(random.choice(treasureColors))

class Timer(turtle.Turtle):
  #creates turtle that can count down time from 300 seconds 
  def __init__(self, x = 0, y = 0):
    turtle.Turtle.__init__(self)
    self.hideturtle( )
    self.penup() 
    self.goto(200, 0)
  def checktime(self):
    global b 
    timeCount = {0}
    userTime = 180
    self.write(userTime, align = "center", font=("Arial", 14, "bold"))
    for i in range(180):
      userTime = userTime - 1
      time.sleep(1)
      self.clear()
      self.write(userTime, align = "center", font=("Arial", 14, "bold")) 
    self.goto(200,200)
    self.write("You both lose! Better luck next time!", align = "center", font=("Arial", 14, "bold"))
    