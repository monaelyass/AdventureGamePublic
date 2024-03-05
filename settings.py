import pygame
import math
import random
from debug import debug
import os

WIDTH = 1024
HEIGHT = 576
FPS = 244

current_directory = os.path.dirname(__file__)

collision_rects = []

attackable_rects = []
