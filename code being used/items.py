from settings import *
from sprites import drops_sprites
import random

class Drop(pygame.sprite.Sprite):
    def __init__(self, x, y, item_type):
        super().__init__()
        self.percentage = [True, False]
        self.spawning = random.choice(self.percentage)
        self.image = pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'Sprites', 'testing Heart.png')).convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)