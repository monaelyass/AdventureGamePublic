from settings import *
from labyrinth import Labyrinth

""" The level class is going to be the main class through which the level (meaning the labyrinth layout) is made.
It will also handle spawning the player and the enemies. So pretty much everything. It is like the main game class
but not in the main file so everything will look prettier :). """


class Level:
    def __init__(self, level, player):
        self.player = player
        self.level = level
        self.size = 6
        # get the display surface
        self.display_surface = pygame.display.get_surface()
        self.labyrinth = Labyrinth(self.level, self.size, self.player)
        self.next_labyrinth = False

    def display(self):
        return self.labyrinth.current_room.room_setup(self.labyrinth.labyrinth_area)

    def update(self, dt):
        dead_enemies = []
        for enemy in self.labyrinth.current_room.enemies:
            self.labyrinth.current_room.enemies[enemy].update(dt)
            if self.labyrinth.current_room.enemies[enemy].dead:
                dead_enemies.append(enemy)
                # self.labyrinth.current_room.enemies.pop(enemy)
                # self.labyrinth.current_room.enemies.pop(i)
        for enemy in dead_enemies:
            self.labyrinth.current_room.enemies.pop(enemy)
        if self.labyrinth.navigate_labyrinth() == True:
            self.next_labyrinth = True
        if self.next_labyrinth:
            self.new_labyrinth()
            self.next_labyrinth = False

    # will define getting to the next labyrinth later
    def new_labyrinth(self):
        self.level += 1
        self.labyrinth = Labyrinth(self.level, self.size + self.level - 1, self.player)