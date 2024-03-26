from sprites import *

# weapon lists
# weapons will have the attributes (in order): image, rect, attack_damage, ranged_weapon, start_up?, cool_down?, durability?
weapon_list = {'wooden_sword': [weapon_sprites['wooden_sword'], 10, False]}

# wait range, attack range, cool down
weapon_enemy_list = {'wooden_sword': [150, 20, 10]}

class Unused(pygame.sprite.Sprite):
    def __init__(self, weapon_type):
        super().__init__()
        self.weapon_info = weapon_list[weapon_type]
        self.rect = self.weapon_info[0].get_rect(topleft=(0, 0))

class Weapon(pygame.sprite.Sprite):
    def __init__(self, image, scale, x, y, type_weapon):
        super().__init__()
        self.image = image
        self.image = pygame.transform.scale(self.image, (scale))
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.speed = 12.5
        self.direction = pygame.math.Vector2()
        self.type_weapon = type_weapon

    #creates the movement of the bullet
    def update(self):
        if self.type_weapon == "standard":
            self.rect.move_ip(self.direction * self.speed)