from settings import *

# managing all sprites that are modular
# put it in here because it looks ugly if you put it here there and everywhere

# Sprites for the room backgrounds
room_sprites = {"testing_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'room1 test.png')).convert_alpha(),
                "trophy_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms', 'treasure room.png')).convert_alpha(),
                "starting_room1": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'room1 test.png')).convert_alpha(),
                "boss_room1": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'room1 test.png')).convert_alpha(),
                "dark_green_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms', 'dark green room.png')).convert_alpha(), 
                "dark_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms', 'dark room.png')).convert_alpha(), 
                "dark_sandstone_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms', 'dark sandstone room.png')).convert_alpha(), 
                "mud_dirt_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms', 'mud dirt room.png')).convert_alpha(), 
                "starting_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms', 'sandstone room.png')).convert_alpha(),
                "stone_pebble_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms', 'stone pebble room.png')).convert_alpha(), 
                "boss_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms', 'stone room.png')).convert_alpha(),
                "boss_two": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms', 'stone room.png')).convert_alpha(),
                "boss_three": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms', 'stone room.png')).convert_alpha(),
                "white_brown_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms', 'white brown room.png')).convert_alpha()}

# Sprites for the doors
right_door_sprites = {"testing_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'horizontal door.png')).convert_alpha(),
                      "trophy_room": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'treasure room door.png')), (-90)),
                      "starting_room1": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'horizontal starting door.png')).convert_alpha(),
                      "boss_room1": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'horizontal boss door.png')).convert_alpha(),
                      "next_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'horizontal next door.png')).convert_alpha(), 
                      "dark_green_room": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'dark green door.png')), (-90)),
                      "dark_room": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'dark door.png')), (-90)),
                      "dark_sandstone_room": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'dark sandstone door.png')), (-90)),
                      "mud_dirt_door": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'mud dirt door.png')), (-90)),
                      "starting_room": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'sandstone door.png')), (-90)),
                      "boss_room": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'stone wall door.png')), (-90)),
                      "boss_two": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'stone wall door.png')), (-90)),
                      "boss_three": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'stone wall door.png')), (-90)),
                      "end_door": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'end door.png')), (-90)),
                      "white_brown_door": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'white brown door.png')), (-90))}

# More Doors
left_door_sprites = {"testing_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'horizontal door.png')).convert_alpha(),
                     "trophy_room": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'treasure room door.png')), (90)),
                     "starting_room1": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'horizontal starting door.png')).convert_alpha(),
                     "boss_room1": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'horizontal boss door.png')).convert_alpha(),
                     "next_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'horizontal next door.png')).convert_alpha(), 
                     "dark_green_room": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'dark green door.png')), (90)),
                     "dark_room": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'dark door.png')), (90)),
                     "dark_sandstone_room": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'dark sandstone door.png')), (90)),
                     "mud_dirt_door": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'mud dirt door.png')), (90)),
                     "starting_room": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'sandstone door.png')), (90)),
                     "boss_room": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'stone wall door.png')), (90)),
                     "boss_two": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'stone wall door.png')), (90)),
                     "boss_three": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'stone wall door.png')), (90)),
                     "end_door": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'end door.png')), (90)),
                     "white_brown_door": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'white brown door.png')), (90))}

# MOOR
up_door_sprites = {"testing_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'vertical door.png')).convert_alpha(),
                   "trophy_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'treasure room door.png')).convert_alpha(),
                   "starting_room1": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'vertical starting door.png')).convert_alpha(),
                   "boss_room1": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'vertical boss door.png')).convert_alpha(),
                   "next_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'vertical next door.png')).convert_alpha(), 
                   "dark_green_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'dark green door.png')).convert_alpha(), 
                   "dark_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'dark door.png')).convert_alpha(), 
                   "dark_sandstone_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'dark sandstone door.png')).convert_alpha(),
                   "mud_dirt_door": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'mud dirt door.png')).convert_alpha(), 
                   "starting_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'sandstone door.png')).convert_alpha(),
                   "boss_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'stone wall door.png')).convert_alpha(),
                   "boss_two": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'stone wall door.png')).convert_alpha(),
                   "boss_three": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'stone wall door.png')).convert_alpha(),
                   "end_door": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'end door.png')).convert_alpha(),
                   "white_brown_door": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'white brown door.png')).convert_alpha()}

# MOORE
down_door_sprites = {"testing_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'vertical door.png')).convert_alpha(),
                     "trophy_room": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'treasure room door.png')), (180)),
                     "starting_room1": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms', 'stone room.png')).convert_alpha(),
                     "boss_room1": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'vertical boss door.png')).convert_alpha(),
                     "next_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'vertical next door.png')).convert_alpha(), 
                     "dark_green_room": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'dark green door.png')), (180)),
                     "dark_room": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'dark door.png')), (180)),
                     "dark_sandstone_room": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'dark sandstone door.png')), (180)),
                     "mud_dirt_door": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'mud dirt door.png')), (180)),
                     "starting_room": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'sandstone door.png')), (180)),
                     "boss_room": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'stone wall door.png')), (180)),
                     "boss_two": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'stone wall door.png')), (180)),
                     "boss_three": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'stone wall door.png')), (180)),
                     "end_door": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'end door.png')), (180)),
                     "white_brown_door": pygame.transform.rotate(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'Rooms Doors', 'white brown door.png')), (180))}

# Room borders
room_borders = [pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'horizontal room border.png')).convert_alpha(),
                pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'vertical room border.png')).convert_alpha()]

# Sprites for attacking
weapon_sprites = {'wooden_sword': pygame.image.load(os.path.join(current_directory, 'Graphics', 'Weapons', 'testing weapon.png')).convert_alpha(),
                  'bullet': pygame.image.load(os.path.join(current_directory, 'Graphics', 'Weapons', 'circle bullet1.png')).convert_alpha(),
                  'melee radius': pygame.image.load(os.path.join(current_directory, 'Graphics', 'Weapons', 'melee_radius.png')).convert_alpha(),
                  'gun': pygame.image.load(os.path.join(current_directory, 'Graphics', 'Weapons', 'melee_radius.png')).convert_alpha()}

# Enemy sprites and what they look like
enemy_sprites = {'testing_enemy': pygame.transform.scale_by(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Characters', 'Enemies', 'slime.png')), 3),
                 'not_used_boss': pygame.transform.scale_by(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Characters', 'Enemies', 'slime.png')), 3),
                 'testing_bowman': pygame.image.load(os.path.join(current_directory,'Graphics', 'Characters', 'Enemies', 'sniper_resting.png')).convert_alpha(),
                 'testing_swordman': pygame.transform.scale_by(pygame.image.load(os.path.join(current_directory, 'Graphics', 'Characters', 'Enemies', 'undead knight.png')).convert_alpha(), 2),
                 'boss_one': pygame.image.load(os.path.join(current_directory, 'Graphics', 'Characters', 'Enemies', 'gargoyle.png')).convert_alpha(),
                 'ghost': pygame.image.load(os.path.join(current_directory, 'Graphics', 'Characters', 'Enemies', 'ghost_right.png')).convert_alpha()}

# Sprites for dropped items
drops_sprites = {'heart': pygame.image.load(os.path.join(current_directory, 'Graphics', 'Sprites', 'testing heart.png')).convert_alpha(),
                 'coin': pygame.image.load(os.path.join(current_directory, 'Graphics', 'Sprites', 'coin.png')),
                 'gem': pygame.image.load(os.path.join(current_directory, 'Graphics', 'Sprites', 'gem.png'))}

# Sprites for the inventory
inventory_sprites = {'inventory_ui': pygame.image.load(os.path.join(current_directory, 'Graphics', 'inventory', 'inventory no bg.png')).convert_alpha(),
                     'melee': pygame.transform.scale_by(pygame.image.load(os.path.join(current_directory, 'Graphics', 'inventory', 'meleesize upgrade.png')).convert_alpha(), 0.75),
                     'fire': pygame.transform.scale_by(pygame.image.load(os.path.join(current_directory, 'Graphics', 'inventory', 'firerate upgrade.png')).convert_alpha(), 0.75),
                     'heart': pygame.transform.scale_by(pygame.image.load(os.path.join(current_directory, 'Graphics', 'inventory', 'maxheart upgrade.png')).convert_alpha(), 0.75),
                     'speed': pygame.transform.scale_by(pygame.image.load(os.path.join(current_directory, 'Graphics', 'inventory', 'movespeed upgrade.png')).convert_alpha(), 0.75),
                     'second_chance': pygame.transform.scale_by(pygame.image.load(os.path.join(current_directory, 'Graphics', 'inventory', 'second chance.png')).convert_alpha(), 0.75),
                     }
