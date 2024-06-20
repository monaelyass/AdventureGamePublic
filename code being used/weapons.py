from sprites import *

# weapon lists
# weapons will have the attributes (in order): name, image, ranged/melee, attack_damage, cool_down?, start_up?, durability?
weapon_list = {'wooden_sword': ['wooden_sword', weapon_sprites['wooden_sword'], 'melee', 1, 75, 0.15],
               'upgraded_sword': ['upgraded_sword', weapon_sprites['wooden_sword'], 'melee', 1, 75, 0.23],
               'gun': ['gun', weapon_sprites['gun'], 'ranged', 1, 80],
               'none': ['none', drops_sprites['gem'], 'melee', 1, 0],
               'upgraded_gun': ['upgraded_gun', weapon_sprites['gun'], 'ranged', 1, 40]}

def sound_effect(name, sound):
    name = pygame.mixer.Sound(os.path.join(current_directory, 'SFX', sound))
    name.set_volume(0.5)
    name.play()

class Unused(pygame.sprite.Sprite):
    def __init__(self, weapon_type):
        super().__init__()
        self.weapon_info = weapon_list[weapon_type]
        self.rect = self.weapon_info[0].get_rect(topleft=(0, 0))

class Weapon(pygame.sprite.Sprite):
    def __init__(self, user, x, y, weapon):
        super().__init__()
        self.user = user
        self.weapon = weapon_list[weapon]
        self.weapon_name = self.weapon[0]
        self.image = self.weapon[1]
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.speed = 12.5
        self.direction = pygame.math.Vector2()
        self.bullets = pygame.sprite.Group()

    def attack(self, target):
        if self.weapon[2] == "melee":
            self.melee_attack(target)
        if self.weapon[2] == "ranged":
            self.ranged_attack(target)

    # need to have looking direction while player is static. Should need for enemies because I will have them constantly moving.


    #takes the looking direction of the chracteter based on image of character 
    #displays a semi circle for a moment which is the radius of the melee attack, depending on direction, the image is rotated to suit its direction
    #if an enemy makes contact with the display it is classified as hit
    def melee_attack(self, target):
        sound_effect("melee_slash", "melee slash.mp3")
        self.user.attack_cooldown = self.weapon[4]
        image = pygame.transform.scale_by(pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'Weapons', 'melee_radius.png')).convert_alpha(), self.weapon[5])
        if self.user.name == "Player":
            if self.user.looking_direction == 'up':
                image_rect = pygame.transform.rotate(image, -90).get_rect(midbottom=self.user.rect.midtop)
                display.blit(pygame.transform.rotate(image, -90), image_rect)
                for objects in attackable_rects:
                    if image_rect.colliderect(objects.rect):
                        sound_effect("enemy_hit", "monster sound.mp3")
                        objects.hit()
            elif self.user.looking_direction == "down":
                image_rect = pygame.transform.rotate(image, 90).get_rect(midtop=self.user.rect.midbottom)
                display.blit(pygame.transform.rotate(image, 90), image_rect)
                for objects in attackable_rects:
                    if image_rect.colliderect(objects.rect):
                        sound_effect("enemy_hit", "monster sound.mp3")
                        objects.hit()
            elif self.user.looking_direction == "left":
                image_rect = image.get_rect(midright=self.user.rect.midleft)
                display.blit(pygame.transform.rotate(image, 0), image_rect)
                for objects in attackable_rects:
                    if image_rect.colliderect(objects.rect):
                        sound_effect("enemy_hit", "monster sound.mp3")
                        objects.hit()
            elif self.user.looking_direction == "right":
                image_rect = pygame.transform.rotate(image, 180).get_rect(midleft=self.user.rect.midright)
                display.blit(pygame.transform.rotate(image, 180), image_rect)
            for objects in attackable_rects:
                if image_rect.colliderect(objects.rect):
                    sound_effect("enemy_hit", "monster sound.mp3")
                    objects.hit()
        else:
            if abs(self.user.direction[1]) >= abs(self.user.direction[0]):
                if self.user.direction[1] >= 0:
                    looking_direction = "down"
                else:
                    looking_direction = "up"
            else:
                if self.user.direction[0] >= 0:
                    looking_direction = 'right'
                else:
                    looking_direction = 'left'
            if looking_direction == 'up':
                image_rect = pygame.transform.rotate(image, -90).get_rect(midbottom=self.user.rect.midtop)
                display.blit(pygame.transform.rotate(image, -90), image_rect)
                if image_rect.colliderect(target.rect):
                    target.hit()
            elif looking_direction == "down":
                image_rect = pygame.transform.rotate(image, 90).get_rect(midtop=self.user.rect.midbottom)
                display.blit(pygame.transform.rotate(image, 90), image_rect)
                if image_rect.colliderect(target.rect):
                    target.hit()
            elif looking_direction == "left":
                image_rect = image.get_rect(midright=self.user.rect.midleft)
                display.blit(pygame.transform.rotate(image, 0), image_rect)
                if image_rect.colliderect(target.rect):
                    target.hit()
            elif looking_direction == "right":
                image_rect = pygame.transform.rotate(image, 180).get_rect(midleft=self.user.rect.midright)
                display.blit(pygame.transform.rotate(image, 180), image_rect)
                if image_rect.colliderect(target.rect):
                    target.hit()
            
            
            # self.melee_cooldown = COOLDOWN_MELEE
            # for objects in attackable_rects:
            #     object_rect = objects.rect
            #     if self.rect.colliderect(object_rect):
            #         objects.hit()
        # for a melee attack we need the direction, the length of the attack as well. Shape i guess should stay the same
        # cool down too

    # gets the angle of the mouse
    # movement that bullet will follow after being shot
    # putting it into a group/list easily updates bullet\
    # cooldown timer for each shot, and if ammo = 0 is in main loop which sets a timer and goes through until it = 0
    def ranged_attack(self, target):
        sound_effect("gun_sound", "Gun sound.mp3")
        angle = math.atan2(target[1] - self.user.rect.centery,
                           target[0] - self.user.rect.centerx)  # gets the angle of the mouse
        bullet = Bullet(self.rect.centerx, self.rect.centery, self.user)
        bullet.direction = pygame.math.Vector2(math.cos(angle), math.sin(
            angle))  # movement that bullet will follow after being shot
        self.bullets.add(bullet)  # easily updates bullet
        self.user.attack_cooldown = self.weapon[4]
        self.user.ammo -= 1
        if self.user.ammo == 0:
            self.user.time_reload = 200



    # for a ranged attack we need the target position (mouse or player), bullet speed will be constant.
    # cool down too, damage of course...?

    # creates the movement of the bullet
    def update(self, player):
        for bullets in self.bullets:
            bullets.update(player)
            display.blit(bullets.image, bullets.rect)

#bullet class takes math inputs for its direction, the sprite, and x and y position which is the character
class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y, user):
        super().__init__()
        self.shooter = user
        self.image = pygame.transform.scale(pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'Weapons', 'circle bullet1.png')).convert_alpha(), (17, 17))
        self.rect = self.image.get_rect(center=self.shooter.rect.center)
        self.direction = pygame.math.Vector2()

    #if bullet goes beyond dimensions, its removed
    def bullet_hit_wall(self):
        if self.rect.x < 35 or self.rect.x > 969 or self.rect.y > 523 or self.rect.y < 35:
            self.kill()
            del self

    #if bullet collides with enemy, hit function is run which takes health away
    #if player collides with enemy, takes character health away
    def bullet_kill(self, player):
        if self.shooter == player:
            print(self)
            me = self
            for objects in attackable_rects:
                if me.rect.colliderect(objects.rect):
                    sound_effect("enemy_hit", "monster sound.mp3")
                    me.kill()
                    del self
                    objects.hit()
        else:
            if self.rect.colliderect(player.rect):
                self.kill()
                del self
                player.hit()

    def update(self, player):
        self.rect.move_ip(self.direction * 12)
        self.bullet_hit_wall()
        self.bullet_kill(player)
