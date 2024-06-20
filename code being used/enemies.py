from sprites import *
from weapons import Weapon


# based on enemy type they will get weapon

# list of what rooms and what levels have what enemies:

which_enemies = {'starting_room': [],
                 'boss_room': ['boss_one'],
                 'testing_room': [],
                 'trophy_room': [],
                 'dark_room': ['testing_enemy'],
                 'dark_green_room': ['testing_bowman', 'testing_enemy'],
                 'dark_sandstone_room': ['testing_enemy', 'testing_bowman', 'testing_enemy'],
                 'boss_two': ['testing_swordman'],
                 'boss_three': ['ghost']
                 }

which_weapon = {'testing_enemy': 'none',
                'testing_bowman': 'gun',
                'boss_one': 'none',
                'testing_swordman': 'wooden_sword',
                'ghost': 'none'}

# this will be based on enemy type and tell the enemy important information for how to behave
# order of info: ideal_dist_from_player, weapon, dont need this anymore, when i think of another stat put it here, drops, chance per drop in same order, chance for double and triple drops, speed, health other stuff when i tink of it
enemy_behaviour = {'testing_enemy': [[100, 150], 'weapon place holder', 300, ['none', 'heart', 'coin', 'gem'], [50, 74, 98, 100], [90, 100], 65, 2],
                   'boss_one': [[200, 300], 'weapon place holder', 300, ['heart', 'coin', 'gem'], [33, 66, 100], [20, 60], 90, 3],
                   'testing_bowman': [[50, 10000], 'gun', 300, ['none', 'heart', 'coin', 'gem'], [40, 74, 98, 100], [90, 100], 90, 2],
                   'testing_swordman': [[160, 200], 'wooden_sword', 300, ['none', 'heart', 'coin', 'gem'], [50, 74, 98, 100], [90, 100], 90, 3],
                   'ghost': [[200, 300], 'weapon place holder', 300, ['heart', 'coin', 'gem'], [33, 66, 100], [20, 60], 100, 4]}
# which attack they use will be based on enemy type and weapon ig, but type and weapon are directly the same

# I need to make the enemy attack once in ideal range.
# Need to figure out how to end attack state! Multiple ways to end it? When to start it? Fuck?

# enemy class that manages, well, the enemies


class Enemies(pygame.sprite.Sprite):
    def __init__(self, enemy_type, pos, player, room):
        super().__init__()
        self.pos = pos
        self.name = "Enemy"
        self.previous_pos = pos
        self.enemy_type = enemy_type
        self.image = enemy_sprites[self.enemy_type]
        self.rect = self.image.get_rect(topleft=self.pos)
        self.direction = pygame.math.Vector2()
        self.behaviour = enemy_behaviour[self.enemy_type]
        self.speed = self.behaviour[6]
        self.dead = False
        self.player = player
        self.attacking = False
        self.health = self.behaviour[7]
        self.loss_health_cooldown = 0
        self.changed_stats = []
        self.charge_up = 0
        self.distance = 0
        self.items = []
        self.get_enemy_items()
        self.room = room
        self.attack_start_time = 0
        self.weapon = Weapon(self, self.rect.x, self.rect.y, which_weapon[self.enemy_type])
        if self.enemy_type == 'testing_bowman':
            self.ammo = 1000
            self.reloaded = False
            self.time_reload = 0
        self.attack_cooldown = 0
        self.ghost_images = [pygame.image.load(os.path.join(current_directory, 'Graphics', 'Characters',
                                                            'Enemies', 'ghost_right.png')).convert_alpha(),
                             pygame.image.load(os.path.join(current_directory, 'Graphics', 'Characters',
                                                            'Enemies', 'ghost_left.png')).convert_alpha()]

    # just to get a random number for enemy drop chances
    @staticmethod
    def odds_of_100():
        return random.randint(1, 100)

    # getting which drops the enemy has
    def get_enemy_items(self):
        number_of_drops = 1
        if self.odds_of_100() >= self.behaviour[5][1]:
            number_of_drops = 3
        elif self.odds_of_100() >= self.behaviour[5][0]:
            number_of_drops = 2
        for i in range(number_of_drops):
            item_num = self.odds_of_100()
            chosen_item = ''
            for j in range(len(self.behaviour[4])):
                if item_num <= self.behaviour[4][j]:
                    chosen_item = self.behaviour[3][j]
                    break
            if chosen_item == 'none':
                break
            self.items.append(chosen_item)

    # this function will be a big boy of behaviour... how idk yet, but we'll figure it out!
    # it will also be heavily based on weapons, BUT MICHAEL HASN'T HECKING DONE THOSE YET!!!! >>>>:((((((
    # this function activates once the player is within a certain range of the enemy.
    # it then executes an attack based on which type of enemy the enemy is
    def attack(self, dt):
        if self.charge_up > 0:
            self.charge_up -= 1
        if self.charge_up <= 0:

            attack_goal = self.player.rect.center
            angle = math.atan2(attack_goal[1] - self.rect.centery, attack_goal[0] - self.rect.centerx)
            if self.enemy_type == 'testing_enemy':
                self.direction = pygame.math.Vector2(math.cos(angle), math.sin(angle))
                self.changed_stats = [['speed', 65]]
                self.speed = 95
                self.rect.x += self.direction.x * self.speed * dt * 0.707
                self.collision_check("horizontal")
                self.rect.y += self.direction.y * self.speed * dt * 0.707
                self.collision_check("vertical")
                if self.rect.colliderect(self.player.rect):
                    self.player.hit()
                    self.end_attack()

            elif self.enemy_type == 'boss_one':
                if pygame.time.get_ticks() - self.attack_start_time < 3000:
                    self.direction = pygame.math.Vector2(math.sin(angle), -math.cos(angle))
                    self.rect.x += self.direction.x * self.speed * dt * 0.707
                    self.collision_check("horizontal")
                    self.rect.y += self.direction.y * self.speed * dt * 0.707
                    self.collision_check("vertical")
                else:
                    self.direction = pygame.math.Vector2(math.cos(angle), math.sin(angle))
                    self.changed_stats = [['speed', self.speed]]
                    self.speed = 105
                    self.rect.x += self.direction.x * self.speed * dt * 0.707
                    self.collision_check("horizontal")
                    self.rect.y += self.direction.y * self.speed * dt * 0.707
                    self.collision_check("vertical")
                    if self.rect.colliderect(self.player.rect):
                        self.end_attack()

            elif self.enemy_type == 'ghost':

                if self.health < 3:
                    self.speed = 130
                    self.direction = pygame.math.Vector2(math.cos(angle), math.sin(angle))
                    self.changed_stats = [['speed', 100]]
                    self.speed = 150
                    self.rect.x += self.direction.x * self.speed * dt * 0.707
                    self.collision_check("horizontal")
                    self.rect.y += self.direction.y * self.speed * dt * 0.707
                    self.collision_check("vertical")
                    if self.rect.colliderect(self.player.rect):
                        self.player.hit()
                        self.end_attack()
                elif self.health >= 3:
                    if pygame.time.get_ticks() - self.attack_start_time < 3000:
                        self.direction = pygame.math.Vector2(math.sin(angle), -math.cos(angle))
                        self.rect.x += self.direction.x * self.speed * dt * 0.707
                        self.collision_check("horizontal")
                        self.rect.y += self.direction.y * self.speed * dt * 0.707
                        self.collision_check("vertical")
                    else:
                        self.direction = pygame.math.Vector2(math.cos(angle), math.sin(angle))
                        self.changed_stats = [['speed', 100]]
                        self.speed = 150
                        self.rect.x += self.direction.x * self.speed * dt * 0.707
                        self.collision_check("horizontal")
                        self.rect.y += self.direction.y * self.speed * dt * 0.707
                        self.collision_check("vertical")
                        if self.rect.colliderect(self.player.rect):
                            self.end_attack()

            elif self.enemy_type == 'testing_bowman':
                if self.attack_cooldown <= 0 < self.ammo:
                    self.weapon.attack([self.player.rect.centerx, self.player.rect.centery])

            elif self.enemy_type == 'testing_swordman':
                self.direction = pygame.math.Vector2(math.cos(angle), math.sin(angle))
                self.rect.x += self.direction.x * self.speed * dt * 0.707
                self.collision_check("horizontal")
                self.rect.y += self.direction.y * self.speed * dt * 0.707
                self.collision_check("vertical")
                if abs(self.direction[0]) > abs(self.direction[1]):
                    if abs(self.find_player()[1]) < 60:
                        self.weapon.attack(self.player)
                        self.end_attack()
                else:
                    if abs(self.find_player()[1]) < 120:
                        self.weapon.attack(self.player)
                        self.end_attack()



        # this is just for test, will completely change and get rid of this when i have WEAPONS!!!!! >:(

    # this is to set back to normal any stats changed during the attack
    def end_attack(self):
        self.attacking = False
        for change_back in self.changed_stats:
            setattr(self, change_back[0], change_back[1])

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

    # this is the base function of the enemy to get them moving and see how close they are to the player
    def input(self, dt):
        self.direction = pygame.math.Vector2(self.player.rect.center) - pygame.math.Vector2(self.rect.center)
        self.distance = self.direction.length()
        if self.attacking == True:
            return
        if abs(self.find_player()[1]) >= self.behaviour[0][0] and abs(self.find_player()[1]) <= self.behaviour[0][1]:
            if self.attacking == False:
                self.direction.x = 0
                self.direction.y = 0
                self.attack_start_time = pygame.time.get_ticks()
                self.attacking = True
                self.charge_up = self.behaviour[2] * dt
        elif abs(self.find_player()[1]) < self.behaviour[0][0]:
            if self.find_player()[0][0] < 0:
                self.direction.x = -1
            elif self.find_player()[0][0] > 1:
                self.direction.x = 1
            else:
                self.direction.x = 0
            if self.find_player()[0][1] < -1:
                self.direction.y = -1
            elif self.find_player()[0][1] > 1:
                self.direction.y = 1
            else:
                self.direction.y = 0

    # after the direction is gotten from self.input(), the enemy moves with this function
    def move(self, dt):
        self.find_player()

        if self.direction.length_squared() > 0:
            self.direction.normalize_ip()

        self.rect.x += self.direction.x * self.speed * dt * 0.707
        self.collision_check("horizontal")
        self.rect.y += self.direction.y * self.speed * dt * 0.707
        self.collision_check("vertical")

    # this detects collision with any object in the collision_rects list and stops overlap
    # it also stops enemies from overlapping
    def collision_check(self, way):
        self.room.enemies = self.room.enemies
        if way == "horizontal":
            if self.direction.x < 0:
                for rects in collision_rects:
                    if rects.colliderect(self.rect):
                        self.rect.left = rects.right
                for enemy in self.room.enemies:
                    if enemy == self:
                        pass
                    else:
                        if self.rect.colliderect(enemy.rect):
                            self.rect.left = enemy.rect.right
            elif self.direction.x > 0:
                for rects in collision_rects:
                    if rects.colliderect(self.rect):
                        self.rect.right = rects.left
                for enemy in self.room.enemies:
                    if enemy == self:
                        pass
                    else:
                        if self.rect.colliderect(enemy.rect):
                            self.rect.right = enemy.rect.left
        elif way == "vertical":
            if self.direction.y < 0:
                for rects in collision_rects:
                    if rects.colliderect(self.rect):
                        self.rect.top = rects.bottom
                for enemy in self.room.enemies:
                    if enemy == self:
                        pass
                    else:
                        if self.rect.colliderect(enemy.rect):
                            self.rect.top = enemy.rect.bottom
            elif self.direction.y > 0:
                for rects in collision_rects:
                    if rects.colliderect(self.rect):
                        self.rect.bottom = rects.top
                for enemy in self.room.enemies:
                    if enemy == self:
                        pass
                    else:
                        if self.rect.colliderect(enemy.rect):
                            self.rect.bottom = enemy.rect.top

    # exactly as the name says, the enemy loses health
    def lose_health(self):
        if self.loss_health_cooldown == 0:
            self.loss_health_cooldown = int(FPS * 0.05)
            self.health -= 1
            if self.health == 0:
                self.die()

    # if the enemy gets hit this function is executed to end the attack stage and lose health
    def hit(self):
        self.end_attack()
        if self.enemy_type == 'boss_one':
            self.speed = self.speed * 1.2
        self.lose_health()

    def die(self):
        self.dead = True

    # def heart_drop(self):
    #     heart = Drop(self.rect.centerx, self.rect.centery)
    #     if self.dead:
    #         display.blit(heart.image, heart.rect.center)

    # Everything needed for the enemy to work is kept here. It runs every frame and updates the enemy
    def update(self, dt):
        self.input(dt)
        self.weapon.update(self.player)
        # self.heart_drop()
        if self.attacking:
            self.attack(dt)
        else:
            self.move(dt)
        if self.loss_health_cooldown > 0:
            self.loss_health_cooldown -= 1
        self.attack_cooldown -= 1
        if self.enemy_type == "ghost":
            if self.direction.x > 0:
                self.image = self.ghost_images[0]
            elif self.direction.x < 0:
                self.image = self.ghost_images[1]
            else:
                pass


