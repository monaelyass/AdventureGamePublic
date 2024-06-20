from settings import *
from labyrinth import Labyrinth
from items import Drop
from menus import main_menu

""" The level class is going to be the main class through which the level (meaning the labyrinth layout) is made.
It will also handle spawning the player and the enemies. So pretty much everything. It is like the main game class
but not in the main file so everything will look prettier :). """


class Level:
    def __init__(self, level, player):

        # all the basic info that is needed
        self.player = player
        self.level = level
        self.size = 6
        # get the display surface
        self.display_surface = pygame.display.get_surface()
        self.labyrinth = Labyrinth(self.level, self.size, self.player)
        self.next_labyrinth = False

        # these are for the story scenes in between bosses
        self.scene_1 = True
        self.scene_fight_1 = True
        self.scene_fight_1_2 = True
        self.scene_fight_2 = True
        self.scene_fight_2_2 = True
        self.scene_fight_3 = True
        self.display_c = False
        self.display_p = False
        self.final_scene = False
        self.font = pygame.font.Font('ArcadeClassic.ttf', 30)

    # this displays the background
    def display(self):
        return self.labyrinth.current_room.room_setup(self.labyrinth.labyrinth_area)

    # this is used for enemy drops so that they don't all gather and spawn on the same exact pixel
    @staticmethod
    def pixel_offset():
        return random.randint(-25, 25)

    # main function of the class
    def update(self, dt):
        # displays cutscenes and text
        self.character_cutscene()
        self.display_text()

        # this updates the enemies so that they can move and also handles their death (disappearing and dropping items)
        for enemy in self.labyrinth.current_room.enemies:
            enemy.update(dt)
            if enemy.dead:
                for item in enemy.items:
                    self.labyrinth.current_room.spawn_item(
                        Drop(enemy.rect.centerx + self.pixel_offset(), enemy.rect.centery + self.pixel_offset(), item))
                enemy.kill()
                attackable_rects.remove(enemy)
                del enemy

        # if there are any dropped collectables in the dungeon, this handles them being picked up
        # it runs the pick_up function of the item which is different for each item and then the item disappears
        for item in self.labyrinth.current_room.items:
            if item.rect.colliderect(self.player.rect):
                item.pick_up(self.player)
                item.kill()

        # this is checking for if the player went through an exit door onto the next labyrinth level
        if self.labyrinth.navigate_labyrinth() == True:
            self.next_labyrinth = True

        # this is a special case, this is the game being beat and resetting everything
        if self.next_labyrinth:
            if self.level == 3:
                self.final_scene = True
                self.reset_game()
                self.player.health = 3
                self.player.ammo = 7
                self.next_labyrinth = False

            # Loading next level
            else:
                self.new_labyrinth()
                self.next_labyrinth = False
        if self.final_scene:
            self.final_cut_scene()

    # This function shows the final cut scene for the game
    def final_cut_scene(self):
        key = pygame.key.get_pressed()
        display.blit(pygame.transform.scale(pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Cutscene', 'floor3post1.png')), (1024, 576)),
            (0, 0))
        display.blit(self.font.render(f'Press   P   to   Proceed', False, (255, 255, 255)), (700, 5))
        if key[pygame.K_p]:
            self.final_scene = False
            self.display_p = False
            main_menu(self.player)

    # Used for displaying text on the final cut scenes
    def display_text(self):
        if self.display_c:
            display.blit(self.font.render(f'Press   C   to   Continue   Reading', False, (255, 255, 255)), (565, 5))
        elif self.display_p:
            display.blit(self.font.render(f'Press   P   to   Proceed', False, (255, 255, 255)), (700, 5))

    # checks for level and variable for the fighting cutscene in the if statement
    # uses user inputs to pass through the functions until next level is reached
    def character_cutscene(self):
        key = pygame.key.get_pressed()
        if self.level == 1 and self.scene_1 == True:
            display.blit(pygame.transform.scale(
                pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Cutscene', 'floor1.png')),
                (1024, 576)), (0, 0))
            self.display_p = True
            if key[pygame.K_p]:
                self.scene_1 = False
                self.display_p = False
                pass
        elif self.level == 2 and self.scene_fight_1 == True:
            self.display_c = True
            display.blit(pygame.transform.scale(pygame.image.load(
                os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Cutscene', 'floor1post1.png')),
                (1024, 576)), (0, 0))
            if key[pygame.K_c]:
                self.scene_fight_1 = False
                self.display_c = False
                pass
        elif self.level == 2 and self.scene_fight_1_2 == True:
            self.display_p = True
            display.blit(pygame.transform.scale(pygame.image.load(
                os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Cutscene', 'floor1post2.png')),
                (1024, 576)), (0, 0))
            if key[pygame.K_p]:
                self.scene_fight_1_2 = False
                self.display_p = False
                pass
        elif self.level == 3 and self.scene_fight_2 == True:
            self.display_c = True
            display.blit(pygame.transform.scale(pygame.image.load(
                os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Cutscene', 'floor2post1.png')),
                (1024, 576)), (0, 0))
            if key[pygame.K_c]:
                self.scene_fight_2 = False
                self.display_c = False
                pass
        elif self.level == 3 and self.scene_fight_2_2 == True:
            self.display_p = True
            display.blit(pygame.transform.scale(pygame.image.load(
                os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Cutscene', 'floor2post2.png')),
                (1024, 576)), (0, 0))
            if key[pygame.K_p]:
                self.scene_fight_2_2 = False
                self.display_p = False
                pass

    # loads the next labyrinth a level up
    def new_labyrinth(self):
        self.level += 1
        self.size = self.level + 5
        self.delete_labyrinth()
        self.labyrinth = Labyrinth(self.level, self.size, self.player)

    # This is for when the player beats the game and restarts from the beginning
    def reset_game(self):
        self.level = 1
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

    # Reloads the labyrinth with all the same info for if the player dies
    def reload_labyrinth(self):
        self.delete_labyrinth()
        self.labyrinth = Labyrinth(self.level, self.size, self.player)
