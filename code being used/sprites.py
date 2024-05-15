from settings import *

# managing all sprites that are modular
# put it in here because it looks ugly if you put it here there and everywhere

room_sprites = {"testing_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'room1 test.png')).convert_alpha(),
                "trophy_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'room1 test.png')).convert_alpha(),
                "starting_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'room1 test.png')).convert_alpha(),
                "boss_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'room1 test.png')).convert_alpha()}


right_door_sprites = {"testing_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'horizontal door.png')).convert_alpha(),
                      "trophy_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'horizontal treasure door.png')).convert_alpha(),
                      "starting_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'horizontal starting door.png')).convert_alpha(),
                      "boss_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'horizontal boss door.png')).convert_alpha(),
                      "next_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'horizontal next door.png')).convert_alpha()}

left_door_sprites = {"testing_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'horizontal door.png')).convert_alpha(),
                     "trophy_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'horizontal treasure door.png')).convert_alpha(),
                     "starting_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'horizontal starting door.png')).convert_alpha(),
                     "boss_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'horizontal boss door.png')).convert_alpha(),
                     "next_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'horizontal next door.png')).convert_alpha()}

up_door_sprites = {"testing_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'vertical door.png')).convert_alpha(),
                   "trophy_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'vertical treasure door.png')).convert_alpha(),
                   "starting_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'vertical starting door.png')).convert_alpha(),
                   "boss_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'vertical boss door.png')).convert_alpha(),
                   "next_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'vertical next door.png')).convert_alpha()}

down_door_sprites = {"testing_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'vertical door.png')).convert_alpha(),
                     "trophy_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'vertical treasure door.png')).convert_alpha(),
                     "starting_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'vertical starting door.png')).convert_alpha(),
                     "boss_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'vertical boss door.png')).convert_alpha(),
                     "next_room": pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'vertical next door.png')).convert_alpha()}

room_borders = [pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'horizontal room border.png')).convert_alpha(),
                pygame.image.load(os.path.join(current_directory, 'Graphics', 'Backgrounds', 'vertical room border.png')).convert_alpha()]

weapon_sprites = {'wooden_sword': pygame.image.load(os.path.join(current_directory, 'Graphics', 'Weapons', 'testing weapon.png')).convert_alpha(),
                  'bullet': pygame.image.load(os.path.join(current_directory, 'Graphics', 'Weapons', 'circle bullet1.png')).convert_alpha(),
                  'melee radius': pygame.image.load(os.path.join(current_directory, 'Graphics', 'Weapons', 'melee_radius.png')).convert_alpha(),
                  'gun': pygame.image.load(os.path.join(current_directory, 'Graphics', 'Weapons', 'melee_radius.png')).convert_alpha()}

enemy_sprites = {'testing_enemy': pygame.image.load(os.path.join(current_directory, 'Graphics', 'Characters', 'Enemies', 'shit.png')).convert_alpha(),
                 'boss_one': pygame.image.load(os.path.join(current_directory, 'Graphics', 'Characters', 'Enemies', 'slime.png')),
                 'testing_bowman': pygame.image.load(os.path.join(current_directory,'Graphics', 'Characters', 'blueguy no bg with scythe.png')).convert_alpha(),
                 'testing_swordman': pygame.image.load(os.path.join(current_directory, 'Graphics', 'Characters', 'Enemies', 'banana.png')).convert_alpha()}

drops_sprites = {'heart': pygame.image.load(os.path.join(current_directory, 'Graphics', 'Sprites', 'testing heart.png')).convert_alpha(),
                 'coin': pygame.image.load(os.path.join(current_directory, 'Graphics', 'Sprites', 'testing coin.png')),
                 'gem': pygame.image.load(os.path.join(current_directory, 'Graphics', 'Sprites', 'testing gem.png'))}

inventory_sprites = {'inventory_ui': pygame.image.load(os.path.join(current_directory, 'Graphics', 'inventory', 'inventory no bg.png')).convert_alpha()}
