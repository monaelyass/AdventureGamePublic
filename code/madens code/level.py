from settings import *
from labyrinth import Labyrinth

""" The level class is going to be the main class through which the level (meaning the labyrinth layout) is made.
It will also handle spawning the player and the enemies. So pretty much everything. It is like the main game class
but not in the main file so everything will look prettier :). """


class Level:
    def __init__(self, level, player):
        self.player = player
        # get the display surface
        self.display_surface = pygame.display.get_surface()
        self.labyrinth = Labyrinth(level, 6, self.player)

    def display(self):
        return self.labyrinth.current_room.room_setup(self.labyrinth.labyrinth_area)

    def update(self):
        self.labyrinth.navigate_labyrinth()

    # will define getting to the next labyrinth later
