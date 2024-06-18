from sprites import *
from enemies import Enemies
from enemies import which_enemies
from items import Drop

""" This class will be dedicated to the spawning of rooms. It will mostly handle the logic of the rooms and how to
figure out which room to use and the placement of doors and the like. This will be based off the layout of the
labyrinth. The big question is if there can be almost any layout for how the doors can be in the rooms
how do we efficiently make the rooms and their pngs.
My best bet it to make the doors and rooms separately and then they can be combined into a single image that
can be used and made efficiently instead of "hard coding" like 60 room designs. 
Once each labyrinth is fully made then the rooms can get their images, this cannot be done earlier because
we need to know how many exits there are and where they are.
Need to create a function to get proper door based on where they lead to and their position in the room"""

# test test test

# functions to get random x and y's inside of borders for enemy spawning

def get_random_x():
    return random.randint(-400, 400)


def get_random_y():
    return random.randint(-200, 200)

room_types = {1: 'dark_room',
              2: 'dark_green_room',
              3: 'dark_sandstone_room'}

# class for managing the rooms themselves and what spawn within them
class Rooms():
    def __init__(self, level, room_type, player, special_room):
        self.room_area = {}
        self.level = level
        if special_room:
            self.room_type = room_type
        else:
            self.room_type = room_types[level]

        self.symbols = {"testing_room": "⬜",
                        "trophy_room": "🟨",
                        "boss_room": "🟪",
                        "starting_room": "🟩",
                        'dark_room': "0"}
        self.location = {}
        self.room_exit = []
        self.enemy_list = which_enemies[self.room_type]
        self.enemies = pygame.sprite.Group()
        self.times_entered = 0
        self.player = player
        self.items = pygame.sprite.Group()
        self.special_room_setup()
    
    def spawn_item(self, item):
        self.items.add(item)

    def special_room_setup(self):
        if self.room_type == "trophy_room":
            for i in range(6):
                if i != 5:
                    self.spawn_item(Drop(WIDTH/2 + get_random_x(), HEIGHT/2 + get_random_y(), 'coin'))
                else:
                    self.spawn_item(Drop(WIDTH/2, HEIGHT/2, 'gem'))

    def get_enemy_spawn_location(self):
        spawn_location = [WIDTH/2, HEIGHT/2]
        if self.room_exit[0] == 'right':
            spawn_location = [150, HEIGHT/2 + get_random_y()]
        elif self.room_exit[0] == 'left':
            spawn_location = [874, HEIGHT/2 + get_random_y()]
        elif self.room_exit[0] == 'up':
            spawn_location = [WIDTH/2 + get_random_x(), 445]
        elif self.room_exit[0] == 'down':
            spawn_location = [WIDTH/2 + get_random_x(), 100]
        return spawn_location

    def enemy_spawn(self):
        for i in range(len(self.enemy_list)):
            beefy_boy = Enemies(self.enemy_list[i], self.get_enemy_spawn_location(), self.player, self)
            self.enemies.add(beefy_boy)
            attackable_rects.append(beefy_boy)

    def enter(self):
        if self.times_entered == 0:
            self.enemy_spawn()
            self.times_entered = 1
        for enemy in self.enemies:
            enemy.rect.x = enemy.previous_pos[0]
            enemy.rect.y = enemy.previous_pos[1]

    def room_setup(self, labyrinth):
        sprites = [[room_sprites[self.room_type], [0, 0]]]
        for exits in self.room_exit:
            if exits == 'right':
                self.right_door_rect = right_door_sprites[labyrinth[self.location[0] + 1, self.location[1]].room_type].get_rect(topright=(1016, 230))
                sprites.append([right_door_sprites[labyrinth[self.location[0] + 1, self.location[1]].room_type], self.right_door_rect])
                if self.room_type == "boss_room" or self.room_type == "boss_two" or self.room_type == "boss_three":
                    self.exit_rect = left_door_sprites['end_door'].get_rect(topleft=(8, 230))
                    sprites.append([left_door_sprites['end_door'], self.exit_rect])
            elif exits == 'left':
                self.left_door_rect = left_door_sprites[labyrinth[self.location[0] - 1, self.location[1]].room_type].get_rect(topleft=(8, 230))
                sprites.append([left_door_sprites[labyrinth[self.location[0] - 1, self.location[1]].room_type], self.left_door_rect])
                if self.room_type == "boss_room" or self.room_type == "boss_two" or self.room_type == "boss_three":
                    self.exit_rect = right_door_sprites['end_door'].get_rect(topright=(1016, 230))
                    sprites.append([right_door_sprites['end_door'], self.exit_rect])
            elif exits == 'up':
                self.up_door_rect = up_door_sprites[labyrinth[self.location[0], self.location[1] - 1].room_type].get_rect(midtop=(512, 0))
                sprites.append([up_door_sprites[labyrinth[self.location[0], self.location[1] - 1].room_type], self.up_door_rect])
                if self.room_type == "boss_room" or self.room_type == "boss_two" or self.room_type == "boss_three":
                    self.exit_rect = down_door_sprites['end_door'].get_rect(midbottom=(512, 572))
                    sprites.append([down_door_sprites['end_door'], self.exit_rect])
            elif exits == 'down':
                self.down_door_rect = down_door_sprites[labyrinth[self.location[0], self.location[1] + 1].room_type].get_rect(midbottom=(512, 572))
                sprites.append([down_door_sprites[labyrinth[self.location[0], self.location[1] + 1].room_type], self.down_door_rect])
                if self.room_type == "boss_room" or self.room_type == "boss_two" or self.room_type == "boss_three":
                    self.exit_rect = up_door_sprites['end_door'].get_rect(midtop=(512, 0))
                    sprites.append([up_door_sprites['end_door'], self.exit_rect])
            self.background = sprites
        collision_rects.append(room_borders[1].get_rect(midleft=(47.5, 39)))
        collision_rects.append(room_borders[1].get_rect(midleft=(47.5, 515)))
        collision_rects.append(room_borders[0].get_rect(midtop=(63.5, 39)))
        collision_rects.append(room_borders[0].get_rect(midtop=(958, 39)))
        for drops in self.items:
            sprites.append([drops.image, drops.rect])
        for enemy in self.enemies:
            sprites.append([enemy.image, enemy.rect])

        return sprites

    # def get_sprites(self):
    #     return self.room_setup()

    def get_symbol(self):
        return self.symbols[self.room_type]

    def set_location(self, location):
        self.location = location

    def get_location(self):
        return self.location

    def set_room_exit(self, exits):
        self.room_exit.append(exits)

    def get_room_exit(self):  # this function should become obsolete
        return self.room_exit

    def check_exiting(self, player):
        if len(self.enemies) != 0:
            return 0
        # will be a function that checks collision with doors
        exit_info = 0
        if 'right' in self.room_exit:
            if self.right_door_rect.colliderect(player.rect):
                exit_info = [[1, 0], [160, 266]]
                for bullet in player.bullets:
                    bullet.kill()
        if 'left' in self.room_exit:
            if self.left_door_rect.colliderect(player.rect):
                exit_info = [[-1, 0], [864, 266]]
                for bullet in player.bullets:
                    bullet.kill()
        if 'up' in self.room_exit:
            if self.up_door_rect.colliderect(player.rect):
                exit_info = [[0, -1], [512, 416]]
                for bullet in player.bullets:
                    bullet.kill()
        if 'down' in self.room_exit:
            if self.down_door_rect.colliderect(player.rect):
                exit_info = [[0, 1], [512, 160]]
                for bullet in player.bullets:
                    bullet.kill()
        if self.room_type == 'boss_room' or self.room_type == 'boss_two' or self.room_type == 'boss_three':
            if self.exit_rect.colliderect(player.rect):
                exit_info = 1
                for bullet in player.bullets:
                    bullet.kill()
        return exit_info

    def delete_room(self):
        for item in self.items:
            item.kill()
            del item
