import turtle
import random
from instructions import * 
import time
from helpers import * 
from winning import * 

instructions() 
screen.onclick(clicky) 
menu() 

user1 = Users(300, 200, "blue")
user2 = Users(100, 200, "purple")

def check_intersect():
  #this function checks to see if/when Blue Purple or Turtle Purple intersects with the treasure 
  hits = [] 
  for t in treasures:
    if not t.hit and t.intersect(user1):
      t.foundTreasure()
      t.hit=True
      winnerB()
    hits.append(t.hit)
    if not t.hit and t.intersect(user2):
      t.foundTreasure()
      t.hit = True
      winnerP()
    hits.append(t.hit) 


def check_location1():
  #this function checks location of Blue Turtle in respect to the treasure and prints location indicators 
  #at the bottom right of the screen 
  tracker = turtle.Turtle()
  tracker.speed(0)
  tracker.hideturtle()
  tracker.color("blue")
  tracker.penup()
  tracker.goto(300, 10) 
  if user1.xcor() > trial.xcor() - 30 and user1.xcor() < trial.xcor() + 30 and user1.ycor() > trial.ycor() - 30 and user1.ycor() < trial.ycor() + 30:
    tracker.write("you're getting hotter")
    time.sleep(.5)
    tracker.clear() 
  if user1.xcor() > trial.xcor() - 60 and user1.xcor() < trial.xcor() + 60 and user1.ycor() > trial.ycor() - 60 and user1.ycor() < trial.ycor() + 60:
    tracker.write("you're getting warmer")
    time.sleep(.5)
    tracker.clear() 
  else: 
    tracker.write("keep trying")
    time.sleep(.5)
    tracker.clear()

def check_location2():
  #this function checks location of Purple Turtle in respect to the treasure and prints location indicators 
  #on the bottom left of the screen
  tracker2 = turtle.Turtle()
  tracker2.speed(0)
  tracker2.hideturtle()
  tracker2.color("purple")
  tracker2.penup()
  tracker2.goto(3, 10) 
  if user2.xcor() > trial.xcor() - 30 and user2.xcor() < trial.xcor() + 30 and user2.ycor() > trial.ycor() - 30 and user2.ycor() < trial.ycor() + 30:
    tracker2.write("you're getting hotter")
    time.sleep(.5)
    tracker2.clear() 
  if user2.xcor() > trial.xcor() - 60 and user2.xcor() < trial.xcor() + 60 and user2.ycor() > trial.ycor() - 60 and user2.ycor() < trial.ycor() + 60:
    tracker2.write("you're getting warmer")
    time.sleep(.5)
    tracker2.clear() 
  else: 
    tracker2.write("keep trying")
    time.sleep(.5)
    tracker2.clear()



#functions to define movement of user1 (blue turtle) 
def user1_left():
  user1.left(7)

def user1_right():
  user1.right(7)
  
def user1_forward():
  user1.forward(10)
  check_intersect()
  check_location1()
  
def user1_backward():
  user1.backward(10) 
  check_intersect()
  check_location1() 
#links user 1 movement functions to keys on the keyboard 
screen.onkey(user1_left, 'j')
screen.onkey(user1_right, 'l')
screen.onkey(user1_forward, 'i')
screen.onkey(user1_backward, 'k')

#functions to define movement of user 2 (purple turtle) 
def user2_left():
  user2.left(7)

def user2_right():
  user2.right(7)

def user2_forward():
  user2.forward(10)
  check_intersect()
  check_location2()
  
def user2_backward():
  user2.backward(10) 
  check_intersect()
  check_location2()

#links user 2 movement functions to keys on the keyboard 
screen.onkey(user2_left, 'a')
screen.onkey(user2_right, 'd')
screen.onkey(user2_forward, 'w')
screen.onkey(user2_backward, 's')

screen.listen() 

#creates shape for treasure 
screen.register_shape("treasure", ((-15,15),(15,15),(15,-15),(-15,-15)))


trial = Treasure() 
treasures = [trial] 

timey = Timer()
timey.checktime() 

# x,y = trial.pos() 
# print x
# print y 

