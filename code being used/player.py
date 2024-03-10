from settings import *
from weapons import Weapon


class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y, theta):
        super().__init__()
        self.image = pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'Weapons', 'circle bullet1.png')).convert_alpha()


class Player(pygame.sprite.Sprite):
    def __init__(self, pos):
        super().__init__()
        self.pos = pos
        self.image = pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'Characters', 'blueguy no bg with scythe.png')).convert_alpha()
        self.rect = self.image.get_rect(topleft=self.pos)
        self.direction = pygame.math.Vector2()
        self.speed = 80
        self.orientation = ''
        # the getting of the weapon is all wrong it should be done through the weapon class
        self.weapon_list = ['wooden_sword']
        self.current_weapon = 'wooden_sword'
        self.weapon = Weapon(self.current_weapon)
        self.attacking = False
        self.displayables = [[self.image, self.rect]]
        self.displayables_clone = self.displayables
        self.shoot = False
        self.cooldown = 0
        self.loss_health_cooldown = 0
        self.health = 3
        self.heart_image = pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'Sprites', 'Testing Heart.png')).convert_alpha()
        self.armour = False

    def hit(self):
        self.loss_health()

    def loss_health(self):
        if self.loss_health_cooldown != 0:
            return
        if self.armour:
            self.break_armour()
            self.loss_health_cooldown = int(FPS * 0.05)
            return
        self.health -= 1
        self.loss_health_cooldown = int(FPS * 0.05)

    def break_armour(self):
        self.armour = False

    def input(self):
        self.direction.update(0, 0)
        key = pygame.key.get_pressed()

        if key[pygame.K_w]:
            self.direction.y -= 1
        if key[pygame.K_s]:
            self.direction.y += 1
        if key[pygame.K_d]:
            self.direction.x += 1
        if key[pygame.K_a]:
            self.direction.x -= 1

        if pygame.mouse.get_pressed() == (1, 0, 0) or key[pygame.K_SPACE]:
            self.shoot = True
            self.is_shooting()

        else:
            self.shoot = False

    def is_shooting(self):
        # this needs to be modular based on the weapon class and the weapon picked
        if self.cooldown == 0:
            self.cooldown = 20

    def move(self, dt):
        if self.direction.length_squared() > 0:
            self.direction.normalize_ip()

        self.rect.x += self.direction.x * self.speed * dt * 0.707
        self.collision_check("horizontal")
        self.rect.y += self.direction.y * self.speed * dt * 0.707
        self.collision_check("vertical")
        self.attack()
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
        for objects in attackable_rects:
            if objects.rect.colliderect(self.rect):
                objects.hit()
                self.hit()

    def update(self, dt):
        self.input()
        self.move(dt)

        for i in range(self.health):
            display.blit(self.heart_image, [5 + (i * 35), 5])

        if self.cooldown > 0:
            self.cooldown -= 1

        if self.loss_health_cooldown > 0:
            self.loss_health_cooldown -= 1
