from settings import *


class Player(pygame.sprite.Sprite):
    def __init__(self, pos):
        super().__init__()
        self.image = pygame.image.load(os.path.join(current_directory, 'Graphics', 'Characters', 'blueguy no bg with scythe.png')).convert_alpha()
        self.rect = self.image.get_rect(topleft=pos)
        self.direction = pygame.math.Vector2()
        self.speed = 5
        self.orientation = ''

    def input(self):
        key = pygame.key.get_pressed()

        if key[pygame.K_w]:
            self.direction.y = -1
        elif key[pygame.K_s]:
            self.direction.y = 1
        else:
            self.direction.y = 0
        if key[pygame.K_d]:
            self.direction.x = 1
        elif key[pygame.K_a]:
            self.direction.x = -1
        else:
            self.direction.x = 0

    def move(self):
        if self.direction.magnitude() != 0:
            self.direction = self.direction.normalize()

        self.rect.x += self.direction.x * self.speed
        self.rect.y += self.direction.y * self.speed

    def get_player_direction(self):
        facing = ''
        if self.direction == [-1, 0]:
            self.orientation = 'left'
        elif self.direction == [1, 0]:
            self.orientation = 'right'
        else:
            self.orientation = ''

    def update(self):
        self.input()
        self.move()
