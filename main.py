from settings import *
import sys
from player import Player
from level import Level


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.screen.fill("black")
        self.clock = pygame.time.Clock()
        pygame.display.set_caption("Project Labyrinth")
        self.player = Player([WIDTH/2, HEIGHT/2])
        self.level = Level(1, self.player)
        self.dt = 0.0

    def run(self):
        while True:
            self.dt = self.clock.tick(FPS) / 100  # ensuring same results for FPS
            for sprites in self.level.display():
                self.screen.blit(sprites[0], sprites[1])
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
            for sprites in self.player.displayables:
                self.screen.blit(sprites[0], sprites[1])
            self.player.update(self.dt)
            self.level.update()
            pygame.display.update()
            self.clock.tick(FPS)


if __name__ == "__main__":
    game = Game()
    game.run()
