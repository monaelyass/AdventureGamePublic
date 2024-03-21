import pygame
import math
import random
from debug import debug
import os
import sys

WIDTH = 1024
HEIGHT = 576
FPS = 144
COOL_DOWN = 75

display = pygame.display.set_mode((WIDTH, HEIGHT))

current_directory = os.path.dirname(__file__)

enemy_list = []

collision_rects = []

attackable_rects = []