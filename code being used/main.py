from settings import *
from player import Player
from level import Level
from inventory import *
from menus import main_menu, death_menu
import sys
from weapons import *

inventory_toggle = False

# this is the opening first menu, the game starts once the menu is exited
main_menu(Player)


# Game class that holds the whole thing together
class Game:

    # setting up basic game information that will be used throughout the game
    def __init__(self):
        pygame.init()
        display.fill("black")
        self.clock = pygame.time.Clock()
        pygame.display.set_caption("Project Labyrinth")
        self.player = Player([WIDTH / 2, HEIGHT / 2])
        self.level = Level(1, self.player)
        self.dt = 0.0

    # this is for resetting the dungeon when the player dies
    def dungeon_reset(self):
        self.level.reload_labyrinth()

    # game loop that runs every frame, updates player and enemies and everything else and draws them all to the screen
    def run(self):
        global inventory_toggle
        while True:
            pygame.mixer.music.stop()
            self.dt = self.clock.tick(FPS) / 100  # Ensuring same results for FPS
            for sprites in self.level.display():
                display.blit(sprites[0], sprites[1])

            # setting up universal basic inputs, like opening the menu and closing the window
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if pygame.key.get_pressed()[pygame.K_ESCAPE]:
                    pygame.mixer.music.load(os.path.join(current_directory, 'SFX', 'Main Menu New Ambiance.mp3'))
                    pygame.mixer.music.set_volume(0.5)
                    pygame.mixer.music.play(-1)
                    main_menu(self.player)
                if event.type == pygame.KEYDOWN and event.key == pygame.K_TAB:
                    if not inventory_toggle:
                        inventory_toggle = True
                    else:
                        inventory_toggle = False
            display.blit(self.player.image, self.player.rect)
            self.player.update(self.dt)
            self.level.update(self.dt)

            if inventory_toggle:
                # after player so that inventory displays overtop player
                Inventory.inv_screen(self.player)
                
            # This is what happens when the player dies, all the stats are reset as well as the dungeon
                Inventory.inv_screen(self.player)
            if self.player.dead and self.player.life == 1:
                death_menu(self.player)
                self.dungeon_reset()
                self.player.health = 3
                self.player.dead = False
                self.player.standard_ammo = 7
                self.player.rect.x = WIDTH / 2
                self.player.rect.y = HEIGHT / 2
            pygame.display.update()
            self.clock.tick(FPS)


if __name__ == "__main__":

    # calls and runs the game
    game = Game()
    game.run()
