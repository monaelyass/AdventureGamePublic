from settings import *

# managing all room sprites

pygame.screen = pygame.display.set_mode((WIDTH, HEIGHT))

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

weapon_sprites = {'wooden_sword': pygame.image.load(os.path.join(current_directory, 'Graphics', 'Weapons', 'testing weapon.png')).convert_alpha()}
