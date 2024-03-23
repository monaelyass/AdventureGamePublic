from settings import *
from weapons import Bullet

mouse_pos = pygame.mouse.get_pos()
center_pos = (WIDTH // 2, HEIGHT // 2)


class Player(pygame.sprite.Sprite):
    def __init__(self, pos):
        super().__init__()
        self.pos = pos
        self.image = pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'Characters', 'main front.png')).convert_alpha()
        self.image = pygame.transform.scale_by(self.image, 3)
        self.rect = self.image.get_rect(topleft=self.pos)
        self.direction = pygame.math.Vector2()
        self.speed = 80
        self.orientation = ''
        # the getting of the weapon is all wrong it should be done through the weapon class
        self.weapon_list = ['wooden_sword']
        self.current_weapon = 'wooden_sword'
        self.attacking = False
        self.shoot = False
        self.cooldown = 0
        self.loss_health_cooldown = 0
        self.health = 3
        self.heart_image = pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'Sprites', 'testing heart.png')).convert_alpha()
        self.armour = False
        self.bullets = pygame.sprite.Group()
        self.coins = 00000
        self.gems = 00
        self.font = pygame.font.Font('ArcadeClassic.ttf', 30)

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
        if key[pygame.K_w] or key[pygame.K_UP]:
            self.image = pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'Characters', 'main back.png')).convert_alpha()
            self.image = pygame.transform.scale_by(self.image, 3)
            self.direction.y -= 1
        if key[pygame.K_s] or key[pygame.K_DOWN]:
            self.image = pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'Characters', 'main front.png')).convert_alpha()
            self.image = pygame.transform.scale_by(self.image, 3)
            self.direction.y += 1
        if key[pygame.K_d] or key[pygame.K_RIGHT]:
            self.image = pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'Characters', 'main right.png')).convert_alpha()
            self.image = pygame.transform.scale_by(self.image, 3)
            self.direction.x += 1
        if key[pygame.K_a] or key[pygame.K_LEFT]:
            self.image = pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'Characters', 'main left.png')).convert_alpha()
            self.image = pygame.transform.scale_by(self.image, 3)
            self.direction.x -= 1
        if pygame.mouse.get_pressed() == (1, 0, 0) or key[pygame.K_SPACE]:
            self.shoot = True
            self.is_shooting()
        else:
            self.shoot = False


    def is_shooting(self):
        if self.shoot == True and self.cooldown == 0:
            mouse_pos = pygame.mouse.get_pos()
            angle = math.atan2(mouse_pos[1] - self.rect.centery, mouse_pos[0] - self.rect.centerx) #gets the angle of the mouse
            bullet = Bullet(self.rect.centerx, self.rect.centery)
            bullet.direction = pygame.math.Vector2(math.cos(angle), math.sin(angle)) #movement that bullet will follow after being shot
            self.bullets.add(bullet) #easily updates bullet
            self.cooldown = COOL_DOWN
    
    def bullet_hit_wall(self):
        for bullet in self.bullets:
                bullet_rect = bullet.rect
                if bullet_rect.x < 35 or bullet_rect.x > 969 or bullet_rect.y > 523 or bullet_rect.y < 35:
                    bullet.kill()
                    del bullet
            
    def bullet_kill(self):
        dead = False
        for bullet in self.bullets:
            dead = False
            for objects in attackable_rects:
                object_rect = objects.rect
                if bullet.rect.colliderect(object_rect):
                    dead = True
                    bullet.kill()
                    objects.hit()
            if dead:
                del bullet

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
        if self.health > 4:
            self.health = 4
        self.input()
        self.move(dt)
        self.is_shooting()
        self.bullets.update()
        self.bullets.draw(display)
        self.bullet_kill()
        self.bullet_hit_wall()

        for i in range(self.health):
            display.blit(self.heart_image, [47 + (i * 35), 5])

        display.blit(self.font.render(f'Coins {'{:05d}'.format(self.coins)}', False, (255, 215, 0)), (805, 0))
        display.blit(self.font.render(f'Gems {'{:02d}'.format(self.gems)}', False, (15, 82, 186)), (680, 0))

        if self.cooldown > 0:
            self.cooldown -= 1

        if self.loss_health_cooldown > 0:
            self.loss_health_cooldown -= 1
        
        if self.cooldown > 0:
            self.cooldown -= 1
