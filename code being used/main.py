from settings import *
from player import Player
from level import Level
from inventory import *
from menus import main_menu
import sys

inventory_toggle = False
main_menu(Player)

class Game:
    def __init__(self):
        pygame.init()
        display.fill("black")
        self.clock = pygame.time.Clock()
        pygame.display.set_caption("Project Labyrinth")
        self.player = Player([WIDTH/2, HEIGHT/2])
        self.level = Level(1, self.player)
        self.dt = 0.0


    def run(self):
        global inventory_toggle
        while True:
            self.dt = self.clock.tick(FPS) / 100  # Ensuring same results for FPS
            for sprites in self.level.display():
                display.blit(sprites[0], sprites[1])
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if pygame.key.get_pressed()[pygame.K_ESCAPE]:
                    main_menu(self.player)
                if event.type == pygame.KEYDOWN and event.key == pygame.K_TAB:
                    if inventory_toggle == False:
                        inventory_toggle = True
                    else:
                        inventory_toggle = False
            display.blit(self.player.image, self.player.rect)
            self.player.update(self.dt)
            self.level.update(self.dt)
            if inventory_toggle == True: #after player so that inventory displays overtop player
                Inventory.inv_screen()
            pygame.display.update()
            self.clock.tick(FPS)

if __name__ == "__main__":
    game = Game()
    game.run()