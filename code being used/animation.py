from settings import *

class Animation:
    def __init__(self):
        self.sprite_list_up = [""] 
        self.sprite_list_down = [""] 

        self.sprite_list_right = []
        self.sprite_list_right.append(pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'sword right', 'pixil-frame-0.png')).convert_alpha())
        self.sprite_list_right.append(pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'sword right', 'pixil-frame-1.png')).convert_alpha())
        self.sprite_list_right.append(pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'sword right', 'pixil-frame-2.png')).convert_alpha())
        self.sprite_list_right.append(pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'sword right', 'pixil-frame-3.png')).convert_alpha())
        self.sprite_list_right.append(pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'sword right', 'pixil-frame-4.png')).convert_alpha())
        self.sprite_list_right.append(pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'sword right', 'pixil-frame-5.png')).convert_alpha())
        self.sprite_list_right.append(pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'sword right', 'pixil-frame-6.png')).convert_alpha())
        self.sprite_list_right.append(pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'sword right', 'pixil-frame-7.png')).convert_alpha())
        self.sprite_list_right.append(pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'sword right', 'pixil-frame-8.png')).convert_alpha())
        self.sprite_list_right.append(pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'sword right', 'pixil-frame-9.png')).convert_alpha())
        self.sprite_list_right.append(pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'sword right', 'pixil-frame-10.png')).convert_alpha())
        self.sprite_list_right.append(pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'sword right', 'pixil-frame-11.png')).convert_alpha())
        self.sprite_list_right.append(pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'sword right', 'pixil-frame-12.png')).convert_alpha())
        
        self.current_sprite = 0
        self.image = self.sprite_list_right[self.current_sprite]