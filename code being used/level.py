from settings import *
from labyrinth import Labyrinth
from items import Drop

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
        self.scene_1 = True
        self.font = pygame.font.Font('ArcadeClassic.ttf', 30)

    def display(self):
        return self.labyrinth.current_room.room_setup(self.labyrinth.labyrinth_area)

    @staticmethod
    def pixel_offset():
        return random.randint(-25, 25)

    def update(self, dt):
        self.character_cutscene()
        for enemy in self.labyrinth.current_room.enemies:
            enemy.update(dt)
            if enemy.dead:
                for item in enemy.items:
                    self.labyrinth.current_room.spawn_item(Drop(enemy.rect.centerx + self.pixel_offset(), enemy.rect.centery + self.pixel_offset(), item))
                enemy.kill()
                attackable_rects.remove(enemy)
                del enemy
                # self.labyrinth.current_room.enemies.pop(enemy)
                # self.labyrinth.current_room.enemies.pop(i)
        for item in self.labyrinth.current_room.items:
            if item.rect.colliderect(self.player.rect):
                item.pick_up(self.player)
                item.kill()
        if self.labyrinth.navigate_labyrinth() == True:
            self.next_labyrinth = True
        if self.next_labyrinth:
            self.new_labyrinth()
            self.next_labyrinth = False

    # will define getting to the next labyrinth later

    def character_cutscene(self):
        if self.level == 1 and self.scene_1 == True:
            display.blit(pygame.transform.scale(pygame.image.load(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'options menu.png')), (1024, 576)), (0, 0))
            key = pygame.key.get_pressed()
            display.blit(self.font.render(f'Press   C   to   continue', False, (255, 255, 255)), (670, 545))
            if key[pygame.K_c]:
                self.scene_1 = False
                pass

    def new_labyrinth(self):
        self.level += 1
        self.size = self.level + 5
        self.delete_labyrinth()
        self.labyrinth = Labyrinth(self.level, self.size, self.player)

    # This function deletes every single class that was created in the previous labyrinth to eliminate lag
    def delete_labyrinth(self):
        for room in self.labyrinth.room:
            for enemy in self.labyrinth.room[room].enemies:
                enemy.kill()
                attackable_rects.remove(enemy)
                del enemy
            self.labyrinth.room[room].delete_room()
            del room
        del self.labyrinth

    def reload_labyrinth(self):
        self.delete_labyrinth()
        self.labyrinth = Labyrinth(self.level, self.size, self.player)
