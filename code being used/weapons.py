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
