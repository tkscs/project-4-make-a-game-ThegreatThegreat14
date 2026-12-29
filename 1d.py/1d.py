import random
import pygame
import sys
import time
from PIL import Image

Player_Position_X = 0
Player_Position_Y = 0
Player_Direction = 90

img = Image.open("pixil-frame-0.png").convert("L")
Width, Height = img.size
Pixels = img.load()
Walls = []
for x in range(Width):
    for y in range(Height):
        if Pixels[x, y] == 0:
            Walls.append(f"({x},{y})")

def Move_Left():
    global Player_Position_X
    if Player_Position_X > 0:
        Player_Position_X = Player_Position_X - 1

def Move_Right():
    global Player_Position_X
    if Player_Position_X < Width:
        Player_Position_X = Player_Position_X + 1

def Move_Forward():
    global Player_Position_Y
    if Player_Position_Y < Height:
        Player_Position_Y = Player_Position_Y + 1

def Move_Backward():
    global Player_Position_Y
    if Player_Position_Y > 0:
        Player_Position_Y = Player_Position_Y - 1

def Turn_Left():
    global Player_Direction
    Player_Direction = (Player_Direction + 1)%360

def Turn_Right():
    global Player_Direction
    Player_Direction = (Player_Direction - 1)%360

print(Walls)