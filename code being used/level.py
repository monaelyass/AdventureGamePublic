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
        print(self.labyrinth.current_room.enemy_list)
        for i in range(len(self.labyrinth.current_room.enemy_list)):
            self.labyrinth.current_room.enemies[i].update(dt)
            if self.labyrinth.current_room.enemies[i].dead == True:
                self.labyrinth.current_room.enemy_list.pop(0)
                # self.labyrinth.current_room.enemies.pop(i)
        if self.labyrinth.navigate_labyrinth() == True:
            self.next_labyrinth = True
        if self.next_labyrinth:
            self.new_labyrinth()
            self.next_labyrinth = False

    # will define getting to the next labyrinth later
    def new_labyrinth(self):
        self.level += 1
        self.labyrinth = Labyrinth(self.level, self.size + self.level - 1, self.player)