from settings import *
from labyrinth import Labyrinth

""" The level class is going to be the main class through which the level (meaning the labyrinth layout) is made.
It will also handle spawning the player and the enemies. So pretty much everything. It is like the main game class
but not in the main file so everything will look prettier :). """


class Level:
    def __init__(self, level, player):
        self.player = player
        self.level = level
        self.size = level + 5
        # get the display surface
        self.display_surface = pygame.display.get_surface()
        self.labyrinth = Labyrinth(self.level, self.size, self.player)
        self.next_labyrinth = False

    def display(self):
        holding_list = []
        final_list = []
        for drops in self.labyrinth.current_room.items:
            holding_list.append([drops.image, drops.rect])
        for sublist in holding_list:
            print(final_list)
            final_list = self.labyrinth.current_room.room_setup(self.labyrinth.labyrinth_area).append(sublist)
            print(final_list)
        return self.labyrinth.current_room.room_setup(self.labyrinth.labyrinth_area)



    def update(self, dt):
        for enemy in self.labyrinth.current_room.enemies:
            enemy.update(dt)
            if enemy.dead:
                self.labyrinth.current_room.spawn_item(enemy.items[0])
                enemy.kill()
                attackable_rects.remove(enemy)
                # self.labyrinth.current_room.enemies.pop(enemy)
                # self.labyrinth.current_room.enemies.pop(i)
        if self.labyrinth.navigate_labyrinth() == True:
            self.next_labyrinth = True
        if self.next_labyrinth:
            self.new_labyrinth()
            self.next_labyrinth = False

    # will define getting to the next labyrinth later
    def new_labyrinth(self):
        self.level += 1
        self.size = self.level + 5
        self.labyrinth = Labyrinth(self.level, self.size, self.player)