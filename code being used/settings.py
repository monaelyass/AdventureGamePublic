# this is the base file that has all the most important fundamental information for the game to work1024

# importing libraries that need to be accessed throughout the whole game
import pygame
import math
import random
from debug import debug
import os
import sys

# basic game information and setup
WIDTH = 1024
HEIGHT = 576
FPS = 144
COOLDOWN_MELEE = 50

display = pygame.display.set_mode((WIDTH, HEIGHT))

current_directory = os.path.dirname(__file__)

# This is used to hold all static rects that can be collided with
collision_rects = []

# This is used to hold all rects that can be attacked by the player
attackable_rects = []

# This is used to hold all rects that can picked up (automatically) by the player
collectables = []

# This is used to hold and update all projectiles on the screen
projectiles = pygame.sprite.Group()
