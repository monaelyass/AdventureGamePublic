from sprites import *

# based on enemy type they will get weapon

# list of what rooms and what levels have what enemies:

which_enemies = {'starting_room': [],
                 'boss_room': [],
                 'testing_room': ['testing_enemy', 'testing_enemy'],
                 'trophy_room': []
                 }

# enemy class that manages, well, the enemies
class Enemies(pygame.sprite.Sprite):
    def __init__(self, enemy_type, pos):
        super().__init__()
        self.pos = pos
        self.previous_pos = pos
        self.enemy_type = enemy_type
        self.image = enemy_sprites[self.enemy_type]
        self.rect = self.image.get_rect(topleft=self.pos)
        self.direction = pygame.math.Vector2()
        self.speed = 80
        self.direction.x = -1
        self.loot = []
        self.dead = False

    def move(self, dt):
        if self.direction.length_squared() > 0:
            self.direction.normalize_ip()

        self.rect.x += self.direction.x * self.speed * dt * 0.707
        self.collision_check("horizontal")
        self.rect.y += self.direction.y * self.speed * dt * 0.707
        self.collision_check("vertical")

    def collision_check(self, way):
        if way == "horizontal":
            if self.direction.x < 0:
                for rects in collision_rects:
                    if rects.colliderect(self.rect):
                        self.rect.left = rects.right
            elif self.direction.x > 0:
                for rects in collision_rects:
                    if rects.colliderect(self.rect):
                        self.rect.right = rects.left
        elif way == "vertical":
            if self.direction.y < 0:
                for rects in collision_rects:
                    if rects.colliderect(self.rect):
                        self.rect.top = rects.bottom
            elif self.direction.y > 0:
                for rects in collision_rects:
                    if rects.colliderect(self.rect):
                        self.rect.bottom = rects.top

    def hit(self):
        self.die()

    def die(self):
        self.dead = True

    def update(self, dt):
        self.move(dt)
        display.blit(enemy_sprites[self.enemy_type], self.rect)
