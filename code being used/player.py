from settings import *
from weapons import Weapon
from inventory import *
from animation import Animation
from button import Button

# Basic Setup
pygame.mixer.init()

mouse_pos = pygame.mouse.get_pos()
center_pos = (WIDTH // 2, HEIGHT // 2)


# the player class that manages everything the player character does, handles input and everything else
class Player(pygame.sprite.Sprite):
    # basic setup will all needed variables, stats, images, weapons, etc...
    def __init__(self, pos):
        super().__init__()
        self.pos = pos
        self.name = "Player"
        self.image = pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'Characters', 'main front.png')).convert_alpha()
        self.image = pygame.transform.scale_by(self.image, 3)
        self.rect = self.image.get_rect(topleft=self.pos)
        self.direction = pygame.math.Vector2()
        self.animation = Animation()
        self.speed = 80
        self.orientation = ''
        # the getting of the weapon is all wrong it should be done through the weapon class
        self.weapon_list = ['wooden_sword', 'gun']
        self.current_weapon = Weapon(self, self.rect.x, self.rect.y, 'wooden_sword')
        self.attacking = False
        self.shoot = False
        self.cooldown_bullet = 0
        self.loss_health_cooldown = 0
        self.health = 3
        self.heart_image = pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'Sprites', 'testing heart.png')).convert_alpha()
        self.armour = False
        self.bullets = pygame.sprite.Group()
        self.coins = 0000
        self.gems = 00
        self.font = pygame.font.Font('ArcadeClassic.ttf', 30)
        self.melee_hit = False
        self.melee_cooldown = 0
        self.ammo = 7
        self.max_ammo = 7
        self.reloaded = False
        self.time_reload = 0
        self.attack_cooldown = 0
        self.direction_list = ["up", "down", "right", "left"]
        self.looking_direction = "down"
        self.dead = False
        self.max_health = 3
        self.reload_sound = True
        self.weapon_switch = 0
        self.life = 1
        self.chance = 1
        self.firerate_upgrade = False
        self.melee_upgrade = False 
        self.second_life = True

    # It is a pity system. If you get 200 coins it will automatically turn into one gem.
    def coin_to_gem(self):
        if self.coins >= 300:
            self.gems += 1
            self.coins -= 300

    # Kind of a useless middleman function, but if the player gets hit this runs the loss_health() function
    def hit(self):
        self.loss_health()

    # Makes the player lose health depending on if they have armour that was never added to the game
    def loss_health(self):

        # Makes it so if an enemy is over you for 5 frames you only lose 1 heart not 5
        if self.loss_health_cooldown != 0:
            return
        if self.armour:
            self.break_armour()
            self.loss_health_cooldown = 35
            return
        self.health -= 1
        self.sound_effect("player_hit", "Player hit.mp3")
        self.loss_health_cooldown = 35

    # Function that was never used but would break hypothetical armour
    def break_armour(self):
        self.armour = False

    # This gets all the inputs for the game
    def input(self):
        self.direction.update(0, 0)
        key = pygame.key.get_pressed()

        # This handles movement, depending on what you press you go in a certain direction and also face that way
        if key[pygame.K_w] or key[pygame.K_UP]:
            self.image = pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'Characters', 'main back.png')).convert_alpha()
            self.image = pygame.transform.scale_by(self.image, 3)
            self.direction.y -= 1
            self.looking_direction = self.direction_list[0]
        if key[pygame.K_s] or key[pygame.K_DOWN]:
            self.image = pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'Characters', 'main front.png')).convert_alpha()
            self.image = pygame.transform.scale_by(self.image, 3)
            self.direction.y += 1
            self.looking_direction = self.direction_list[1]
        if key[pygame.K_d] or key[pygame.K_RIGHT]:
            self.image = pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'Characters', 'main right.png')).convert_alpha()
            self.image = pygame.transform.scale_by(self.image, 3)
            self.direction.x += 1
            self.looking_direction = self.direction_list[2]
        if key[pygame.K_a] or key[pygame.K_LEFT]:
            self.image = pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'Characters', 'main left.png')).convert_alpha()
            self.image = pygame.transform.scale_by(self.image, 3)
            self.direction.x -= 1
            self.looking_direction = self.direction_list[3]

        # If you press space or click you will attack, which attack depends on which weapon you currently have
        if pygame.mouse.get_pressed() == (1, 0, 0) or key[pygame.K_SPACE]:
            self.attack()
            self.melee_hit = True
        else:
            self.melee_hit = False
            self.shoot = False
        
        # switches weapon when clicking shift, based on what upgrades and gun type
        if key[pygame.K_LSHIFT] and self.weapon_switch <= 0:
            self.weapon_switch = 50
            if self.current_weapon.weapon_name == 'wooden_sword':
                if self.firerate_upgrade:
                    self.current_weapon = Weapon(self,self.rect.x, self.rect.y, 'upgraded_gun')
                else:
                    self.current_weapon = Weapon(self, self.rect.x, self.rect.y, 'gun')
            elif self.current_weapon.weapon_name == 'gun':
                if self.melee_upgrade:
                    self.current_weapon = Weapon(self, self.rect.x, self.rect.y, 'upgraded_sword')
                else:
                    self.current_weapon = Weapon(self, self.rect.x, self.rect.y, 'wooden_sword')
            elif self.current_weapon.weapon_name == 'upgraded_gun':
                if self.melee_upgrade:
                    self.current_weapon = Weapon(self, self.rect.x, self.rect.y, 'upgraded_sword')
                else:
                    self.current_weapon = Weapon(self, self.rect.x, self.rect.y, 'wooden_sword')
            elif self.current_weapon.weapon_name == 'upgraded_sword':
                if self.firerate_upgrade:
                    self.current_weapon = Weapon(self,self.rect.x, self.rect.y, 'upgraded_gun')
                else:
                    self.current_weapon = Weapon(self, self.rect.x, self.rect.y, 'gun')

    # takes sound wanted and name variable
    def sound_effect(self, name, sound):
        name = pygame.mixer.Sound(os.path.join(current_directory, 'SFX', sound))
        name.set_volume(0.5)
        name.play()

    # Depending on which weapon you have equipped it checks if you are able to attack and if so then attacks
    def attack(self):
        if self.attack_cooldown <= 0 and (self.current_weapon.weapon_name == 'wooden_sword' or self.current_weapon.weapon_name == 'upgraded_sword'):
            self.current_weapon.attack(pygame.mouse.get_pos())
        elif self.attack_cooldown <= 0 < self.ammo:
            self.current_weapon.attack(pygame.mouse.get_pos())

    # This takes the movement input and moves the player
    def move(self, dt):
        if self.direction.length_squared() > 0:
            self.direction.normalize_ip()

        self.rect.x += self.direction.x * self.speed * dt * 0.707
        self.collision_check("horizontal")
        self.rect.y += self.direction.y * self.speed * dt * 0.707
        self.collision_check("vertical")

    # This function, when the player is moving, checks for collisions
    def collision_check(self, way):

        # Checks if the player got hit
        for rects in attackable_rects:
            if self.rect.colliderect(rects):
                self.hit()

        # Checks for wall collisions and puts the player back into place if they are in a wall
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

    # Getting player direction so that the sword can swing in the correct way
    def get_player_direction(self):
        facing = ''
        if self.direction == [-1, 0]:
            self.orientation = 'left'
        elif self.direction == [1, 0]:
            self.orientation = 'right'
        else:
            self.orientation = ''

    # Unused vol function
    def vol(self, button):
        if button.is_clicked():
            self.vol

    # The function that takes and updates everything that you input for the player, updated every frame
    def update(self, dt):

        # If the second chance is bought from the gem shop, it will check if you have a second chance.
        if self.health <= 0 and self.life == 2:
            self.second_life = True
            self.health = 3
            self.life -= 1

        # If you have no health and no second chance, your dead
        if self.health <= 0 and self.life == 1:
            self.dead = True

        # getting the inputs and moving the player
        self.input()
        self.move(dt)

        # pity gems
        self.coin_to_gem()

        # printing the hearts on screen
        for i in range(self.health):
            display.blit(self.heart_image, [47 + (i * 35), 5])

        # Printing the coins and gems on screen
        display.blit(self.font.render(f'Coins   {self.coins:02d}', False, (255, 215, 0)), (805, 5))
        display.blit(self.font.render(f'Gems   {self.gems:01d}', False, (15, 82, 186)), (680, 5))

        # Counting down the cool downs, loss of health, attack, and weapon switch cool downs
        if self.loss_health_cooldown > 0:
            self.loss_health_cooldown -= 1
        self.attack_cooldown -= 1
        self.current_weapon.update(self)
        self.weapon_switch -= 1

        # Reloads the gun so you can have more fun!
        if self.time_reload > 0:
            self.time_reload -= 1
            if self.reload_sound:
                self.sound_effect('reloading_sound', 'Reloading.mp3')
                self.reload_sound = False
            if self.time_reload == 0:
                self.ammo = self.max_ammo
                self.reload_sound = True

        # Displaying all the text to do with weapons (their names and ammo)
        if self.ammo > 0:
            display.blit(self.font.render(f'Ammo     {self.ammo:02d}', False, (255, 255, 125)), (200, 5))
        if self.ammo == 0:
            display.blit(self.font.render(f'Reloading', False, (255, 255, 255)), (200, 5))
        if self.current_weapon.weapon_name == "wooden_sword":
            display.blit(self.font.render(f'wooden  sword', False, (255, 255, 255)), (805, 550))
        if self.current_weapon.weapon_name == "gun":
            display.blit(self.font.render(f'hand  gun', False, (255, 255, 255)), (805, 550))
        if self.current_weapon.weapon_name == "upgraded_sword":
            display.blit(self.font.render(f'long  blade', False, (255, 255, 255)), (805, 550))
        if self.current_weapon.weapon_name == "upgraded_gun":
            display.blit(self.font.render(f'Striker', False, (255, 255, 255)), (805, 550))
        

