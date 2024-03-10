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
    def __init__(self, enemy_type, pos, player):
        super().__init__()
        self.pos = pos
        self.previous_pos = pos
        self.enemy_type = enemy_type
        self.image = enemy_sprites[self.enemy_type]
        self.rect = self.image.get_rect(topleft=self.pos)
        self.direction = pygame.math.Vector2()
        self.speed = 65
        self.loot = []
        self.dead = False
        self.player = player

    # this function will find the player and get the distance from the player
    # and then how the enemy moves will have to be based on which weapon they have... this shtuff hawrd.
    def find_player(self):
        x_diff = self.rect.center[0] - self.player.rect.center[0]
        y_diff = self.rect.center[1] - self.player.rect.center[1]
        distance_to_player = math.sqrt(x_diff**2 + y_diff**2)
        return [[x_diff, y_diff], distance_to_player]

    # this too will need to be made modular. I think based on weapon info these nums will change.
    # behaviour will also need to change and idk how to do that.
    # since it has to be based weapon it should be in weapon??
    def input(self):
        debug(self.find_player())
        if self.find_player()[0][0] < -100:
            self.direction.x = 1
        elif self.find_player()[0][0] > 100:
            self.direction.x = -1
        else:
            self.direction.x = 0
        if self.find_player()[0][1] < -100:
            self.direction.y = 1
        elif self.find_player()[0][1] > 100:
            self.direction.y = -1
        else:
            self.direction.y = 0


    def move(self, dt):
        self.find_player()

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
        self.rect.x = 2000
        self.rect.y = 2000

    def update(self, dt):
        self.input()
        self.move(dt)
        display.blit(enemy_sprites[self.enemy_type], self.rect)
