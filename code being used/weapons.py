from sprites import *

# weapon lists
# weapons will have the attributes (in order): image, rect, attack_damage, ranged_weapon, start_up?, cool_down?, durability?
weapon_list = {'wooden_sword': [weapon_sprites['wooden_sword'], 10, False]}

# wait range, attack range, cool down
weapon_enemy_list = {'wooden_sword': [150, 20, 10]}

class Weapon(pygame.sprite.Sprite):
    def __init__(self, weapon_type):
        super().__init__()
        self.weapon_info = weapon_list[weapon_type]
        self.rect = self.weapon_info[0].get_rect(topleft=(0, 0))

class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load(os.path.join(current_directory, 'Graphics', 'Weapons', 'circle bullet1.png')).convert_alpha()
        self.image = pygame.transform.scale(self.image, (17, 17))
        self.rect = self.image.get_rect()
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = 5
        self.direction = pygame.math.Vector2()

    #moves bullet
    def update(self):
        self.direction.normalize()
        self.rect.move_ip(self.direction * self.speed)