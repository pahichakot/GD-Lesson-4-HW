#This code is a shooting game where you have to click on the girl
import pgzrun
from random import randint

#Dimensions
WIDTH = 800
HEIGHT = 1000

TITLE = "Rescue Mission : Save the Girl!"

#Actor in pygame = Sprite in Scratch

#Get actors
girl = Actor("girl")

#Position actor
girl.pos = 300,400


#Intro
message = "Game Starts..."

#VERY IMPORTANT
#Draw actor on screen
def draw():
    screen.clear()
    screen.fill("light blue")
    girl.draw()
    
    #Print intro message
    screen.draw.text(message,center=(200,20),fontsize = 30, color = "black")

#girl move to different places
def place():
    girl.x = girl.x + randint(0,50)
    girl.y = girl.y - randint(0,50)

#on_mouse_down - in built function which gets triggered when you click on the game screen
def on_mouse_down(pos):
    global message
    #If girl and mouse collide
    if girl.collidepoint(pos):
        message = "You saved her! Good job!"
        place()
    else:
        message = "Try again!"

place()
pgzrun.go()