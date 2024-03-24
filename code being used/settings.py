import pygame
import math
import random
from debug import debug
import os
import sys

WIDTH = 1024
HEIGHT = 576
FPS = 144
COOLDOWN_BULLET = 50
COOLDOWN_MELEE = 100

display = pygame.display.set_mode((WIDTH, HEIGHT))

current_directory = os.path.dirname(__file__)

# This is used to hold all static rects that can be collided with
collision_rects = []

# This is used to hold all rects that can be attacked by the player
attackable_rects = []

# This is used to hold all rects that can picked up (automatically) by the player
collectables = []
