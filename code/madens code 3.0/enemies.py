from settings import *

class Enemies(pygame.sprite.Sprite):
    def __init__(self, , enemy_type, pos):
        super().__init__()
        self.pos = pos
        self.e