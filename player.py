from settings import *
from weapons import Weapon


class Player(pygame.sprite.Sprite):
    def __init__(self, pos):
        super().__init__()
        self.pos = pos
        self.image = pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'Characters', 'blueguy no bg with scythe.png')).convert_alpha()
        self.rect = self.image.get_rect(topleft=self.pos)
        self.direction = pygame.math.Vector2()
        self.speed = 3
        self.orientation = ''
        # the getting of the weapon is all wrong it should be done through the weapon class
        self.weapon_list = ['wooden_sword']
        self.current_weapon = 'wooden_sword'
        self.weapon = Weapon('wooden_sword')
        self.attacking = False
        self.displayables = [[self.image, self.rect]]
        self.displayables_clone = self.displayables

    def input(self):
        weapon_iterator = 0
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
        if key[pygame.K_SPACE]:
            # this is fucked for displaying
            self.attacking = True
            self.attack()
            self.displayables.append([self.weapon.weapon_info[0], self.weapon.rect])

    def move(self, dt):
        if self.direction.magnitude() != 0:
            self.direction = self.direction.normalize()

        debug(self.direction)

        self.rect.x += (self.direction.x * self.speed)
        self.collision_check("horizontal")
        self.rect.y += (self.direction.y * self.speed)
        self.collision_check("vertical")
        # what the flip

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

    def get_player_direction(self):
        facing = ''
        if self.direction == [-1, 0]:
            self.orientation = 'left'
        elif self.direction == [1, 0]:
            self.orientation = 'right'
        else:
            self.orientation = ''

    def attack(self):
        # self.attacking = True
        # idk what the fuck i made
        self.get_player_direction()
        if self.orientation == '':
            self.weapon.rect.center = self.rect.center
        elif self.orientation == 'left':
            self.weapon.rect.x = self.rect.center[0] - 50
            self.weapon.rect.y = self.rect.center[1]


    def update(self, dt):
        self.input()
        self.move(dt)
