from settings import *
import sys
from player import Player
from level import Level
from menus import main_menu


main_menu()

def reset_game():
    pass

class Game:
    def __init__(self):
        pygame.init()
        # self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        display.fill("black")
        self.clock = pygame.time.Clock()
        pygame.display.set_caption("Project Labyrinth")
        self.player = Player([WIDTH/2, HEIGHT/2])
        self.level = Level(1, self.player)
        self.dt = 0.0

    def run(self):
        while True:
            self.dt = self.clock.tick(FPS) / 100  # ensuring same results for FPS
            for sprites in self.level.display():
                display.blit(sprites[0], sprites[1])
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if pygame.key.get_pressed()[pygame.K_ESCAPE]:
                    main_menu()
            for sprites in self.player.displayables:
                display.blit(sprites[0], sprites[1])
            self.player.update(self.dt)
            self.level.update(self.dt)
            pygame.display.update()
            self.clock.tick(FPS)


if __name__ == "__main__":
    game = Game()
    game.run()
