from settings import *
from sprites import drops_sprites

class Drops(pygame.sprite.Sprite):
    def __init__(self, x, y, type):
        super().__init__()
        self.image = drops_sprites
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)

    def heart(self):
        self.image = pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'Sprites', 'testing Heart.png')).convert_alpha()