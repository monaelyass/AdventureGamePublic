#I HATE OOP I HATE OOP I HATE OOP
#this code will handle the drawing of the inventory ui and the interactions with the ui. to actually change what items the player is holding do that in the player file.
import pygame
from sprites import *
class Inventory:
    def __init__(self):
        pass
    def inv_screen():
        display.blit(inventory_sprites["inventory_ui"],(0,0)) #if a blit is lower in the function it will display over top the previous assets