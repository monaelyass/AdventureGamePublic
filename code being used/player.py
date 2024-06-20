from settings import *
from weapons import Weapon
from inventory import *
from animation import Animation
from button import Button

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
        self.speed = 150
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

#   It is a pity system. If you get 200 coins it will automatically turn into one gem.
    def coin_to_gem(self):
        if self.coins >= 200:
            self.gems += 1
            self.coins -= 200
        
    def hit(self):
        self.loss_health()

    def loss_health(self):
        if self.loss_health_cooldown != 0:
            return
        if self.armour:
            self.break_armour()
            self.loss_health_cooldown = 35
            return
        self.health -= 1
        self.sound_effect("player_hit", "Player hit.mp3")
        self.loss_health_cooldown = 35

    def break_armour(self):
        self.armour = False

    def input(self):
        self.direction.update(0, 0)
        key = pygame.key.get_pressed()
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
        if pygame.mouse.get_pressed() == (1, 0, 0) or key[pygame.K_SPACE]:
            self.attack()
            self.melee_hit = True
            # self.is_shooting()
        else:
            self.melee_hit = False
            self.shoot = False
        
        #swtiches weapon when clicking shift, based on what upgrades and gun type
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

    #takes sound wanted and name variable
    def sound_effect(self, name, sound):
        name = pygame.mixer.Sound(os.path.join(current_directory, 'SFX', sound))
        name.set_volume(0.5)
        name.play()

    # def melee(self):
    #     if self.melee_hit == True and self.melee_cooldown == 0:
    #         image = pygame.image.load(os.path.join(current_directory, 'Graphics', 'Weapons', 'melee_radius.png')).convert_alpha()
    #         melee = Weapon(self, self.rect.centerx, self.rect.centery, "wooden_sword")
    #         if self.animation.current_sprite >= (len(self.animation.sprite_list_right) - 1):
    #             self.animation.current_sprite = 0
    #         if self.looking_direction == "up":
    #             image = pygame.transform.rotate(image, -90)
    #             melee = Weapon(image, (150, 75), self.rect.centerx, self.rect.centery - 43, "melee", "placeholder")
    #             display.blit(melee.image, melee.rect)
    #         elif self.looking_direction == "down":
    #             image = pygame.transform.rotate(image, 90)
    #             melee = Weapon(image, (150, 75), self.rect.centerx, self.rect.centery + 43, "melee", "placeholder")
    #             display.blit(melee.image, melee.rect)
    #         elif self.looking_direction == "left":
    #             image = pygame.transform.rotate(image, 0)
    #             melee = Weapon(image, (75, 150), self.rect.centerx - 43, self.rect.centery, "melee", "placeholder")
    #             display.blit(melee.image, melee.rect)
    #         elif self.looking_direction == "right":
    #             image = pygame.transform.rotate(image, 180)
    #             melee = Weapon(image, (75, 150), self.rect.centerx + 43, self.rect.centery, "melee", "placeholder")
    #             display.blit(melee.image, melee.rect)
    #         self.melee_cooldown = COOLDOWN_MELEE
    #         for objects in attackable_rects:
    #             object_rect = objects.rect
    #             if melee.rect.colliderect(object_rect):
    #                 objects.hit()
    #  ==============================================================================================================
    # def melee(self):
    #     if self.melee_hit == True and self.melee_cooldown == 0:
    #         image = pygame.image.load(os.path.join(current_directory, 'Graphics', 'Weapons', 'melee_radius.png')).convert_alpha()
    #         melee = Weapon(image, (150, 75), self.rect.centerx, self.rect.centery, "melee", "placeholder")
    #         self.sound_effect("melee_slash", "Pilot sound melee.mp3")
    #         if self.animation.current_sprite >= (len(self.animation.sprite_list_right) - 1):
    #             self.animation.current_sprite = 0
    #         if self.looking_direction == "up":
    #             image = pygame.transform.rotate(image, -90)
    #             melee = Weapon(image, (150, 75), self.rect.centerx, self.rect.centery - 43, "melee", "placeholder")
    #             display.blit(melee.image, melee.rect)
    #         elif self.looking_direction == "down":
    #             image = pygame.transform.rotate(image, 90)
    #             melee = Weapon(image, (150, 75), self.rect.centerx, self.rect.centery + 43, "melee", "placeholder")
    #             display.blit(melee.image, melee.rect)
    #         elif self.looking_direction == "left":
    #             image = pygame.transform.rotate(image, 0)
    #             melee = Weapon(image, (75, 150), self.rect.centerx - 43, self.rect.centery, "melee", "placeholder")
    #             display.blit(melee.image, melee.rect)
    #         elif self.looking_direction == "right":
    #             image = pygame.transform.rotate(image, 180)
    #             melee = Weapon(image, (75, 150), self.rect.centerx + 43, self.rect.centery, "melee", "placeholder")
    #             display.blit(melee.image, melee.rect)
    #         self.melee_cooldown = COOLDOWN_MELEE
    #         for objects in attackable_rects:
    #             object_rect = objects.rect
    #             if melee.rect.colliderect(object_rect):
    #                 self.sound_effect('enemy_hit_melee', "Enemy hit sound.mp3")
    #                 objects.hit()

    # def go_through_list_right(self):
    #     if self.looking_direction == "right" and self.melee_hit == True and self.melee_cooldown == 0:
    #         self.animation.current_sprite += 1
    #         self.image = self.animation.get_right_sprite()
    #         self.image = pygame.transform.scale_by(self.image, 3)
    #     if self.animation.current_sprite >= (len(self.animation.sprite_list_right) - 1):
    #             self.animation.current_sprite = 0
    #             self.melee_hit = False
    #             self.image = pygame.image.load(
    #         os.path.join(current_directory, 'Graphics', 'Characters', 'main right.png')).convert_alpha()
    #             self.image = pygame.transform.scale_by(self.image, 3)
    #             self.melee_cooldown == COOLDOWN_MELEE
    #
    # def is_shooting(self):
    #     if self.shoot == True and self.cooldown_bullet == 0 and self.ammo > 0 and self.time_reload == 0:
    #         mouse_pos = pygame.mouse.get_pos()
    #         angle = math.atan2(mouse_pos[1] - self.rect.centery, mouse_pos[0] - self.rect.centerx) #gets the angle of the mouse
    #         bullet_image = pygame.image.load(os.path.join(current_directory, 'Graphics', 'Weapons', 'circle bullet1.png')).convert_alpha()
    #         bullet = Weapon(bullet_image, (17, 17), self.rect.centerx, self.rect.centery)
    #         bullet.direction = pygame.math.Vector2(math.cos(angle), math.sin(angle)) #movement that bullet will follow after being shot
    #         self.bullets.add(bullet) #easily updates bullet
    #         self.cooldown_bullet = self.shooting_cooldown
    #         self.ammo -= 1
    #         if self.ammo == 0:
    #             self.time_reload = 200

    def attack(self):
        if self.attack_cooldown <= 0 and (self.current_weapon.weapon_name == 'wooden_sword' or self.current_weapon.weapon_name == 'upgraded_sword'):
            self.current_weapon.attack(pygame.mouse.get_pos())
        elif self.attack_cooldown <= 0 < self.ammo:
            self.current_weapon.attack(pygame.mouse.get_pos())

    # def is_shooting(self):
    #     if self.shoot == True and self.cooldown_bullet == 0 and self.standard_ammo > 0 and self.time_reload == 0:
    #         self.sound_effect("gun_shot", "Gun sound.mp3")
    #         mouse_pos = pygame.mouse.get_pos()
    #         angle = math.atan2(mouse_pos[1] - self.rect.centery, mouse_pos[0] - self.rect.centerx) #gets the angle of the mouse
    #         bullet_image = pygame.image.load(os.path.join(current_directory, 'Graphics', 'Weapons', 'circle bullet1.png')).convert_alpha()
    #         bullet = Weapon(bullet_image, (17, 17), self.rect.centerx, self.rect.centery, "standard", "place_holder")
    #         bullet.direction = pygame.math.Vector2(math.cos(angle), math.sin(angle)) #movement that bullet will follow after being shot
    #         self.bullets.add(bullet) #easily updates bullet
    #         self.cooldown_bullet = COOLDOWN_BULLET
    #         self.standard_ammo -= 1
    #         if self.standard_ammo == 0:
    #             self.time_reload = 200

    # def bullet_hit_wall(self):
    #     for bullet in self.bullets:
    #             bullet_rect = bullet.rect
    #             if bullet_rect.x < 35 or bullet_rect.x > 969 or bullet_rect.y > 523 or bullet_rect.y < 35:
    #                 bullet.kill()
    #                 del bullet

    # def bullet_kill(self):
    #     dead = False
    #     for bullet in self.bullets:
    #         dead = False
    #         for objects in attackable_rects:
    #             object_rect = objects.rect
    #             if bullet.rect.colliderect(object_rect):
    #                 dead = True
    #                 bullet.kill()
    #                 objects.hit()
    #         if dead:
    #             del bullet
    #==========================================================================================================
    # def bullet_kill(self):
    #     dead = False
    #     for bullet in self.bullets:
    #         dead = False
    #         for objects in attackable_rects:
    #             object_rect = objects.rect
    #             if bullet.rect.colliderect(object_rect):
    #                 self.sound_effect("hit_sound", "Enemy hit sound.mp3")
    #                 dead = True
    #                 bullet.kill()
    #                 objects.hit()
    #         if dead:
    #             del bullet

    def move(self, dt):
        if self.direction.length_squared() > 0:
            self.direction.normalize_ip()

        self.rect.x += self.direction.x * self.speed * dt * 0.707
        self.collision_check("horizontal")
        self.rect.y += self.direction.y * self.speed * dt * 0.707
        self.collision_check("vertical")

    def collision_check(self, way):
        # this will cease to work if we make things that can be hit such as vases
        for rects in attackable_rects:
            if self.rect.colliderect(rects):
                self.hit()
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

    def vol(self, button):
        if button.is_clicked():
            self.vol

    #def vol(self):
        #return self.vol

  
    def update(self, dt):
        # If the second chance is bought from the gem shop, it will check if you have a second chance.
        if self.health <= 0 and self.life == 2:
            self.second_life = True
            self.health = 3
            self.life -= 1
            
        if self.health <= 0 and self.life == 1:
            self.dead = True
        self.input()
        self.move(dt)
        

        self.coin_to_gem()


        # self.is_shooting()

        #self.go_through_list_right()
        # self.melee()

        for i in range(self.health):
            display.blit(self.heart_image, [47 + (i * 35), 5])

        display.blit(self.font.render(f'Coins   {self.coins:02d}', False, (255, 215, 0)), (805, 5))
        display.blit(self.font.render(f'Gems   {self.gems:01d}', False, (15, 82, 186)), (680, 5))


        if self.loss_health_cooldown > 0:
            self.loss_health_cooldown -= 1

        # if self.cooldown_bullet > 0:
        #     self.cooldown_bullet -= 1
        #
        # if self.melee_cooldown > 0:
        #     self.melee_cooldown -= 1

        self.attack_cooldown -= 1
        self.current_weapon.update(self)
        self.weapon_switch -= 1
        # if self.cooldown_bullet > 0:
        #     self.cooldown_bullet -= 1
        #
        # if self.melee_cooldown > 0:
        #     self.melee_cooldown -= 1

        if self.time_reload > 0:
            self.time_reload -= 1
            if self.reload_sound:
                self.sound_effect('reloading_sound', 'Reloading.mp3')
                self.reload_sound = False
            if self.time_reload == 0:
                self.ammo = self.max_ammo
                # self.standard_ammo = 7
                self.reload_sound = True
        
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
        

