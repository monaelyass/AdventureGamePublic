from settings import *

# this code isn't being used, animation is not the easiest to implement
class Animation(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.current_sprite = 0
        self.sprite_list_right = []
        self.image_right = pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'sword right', 'pixil-frame-5.png')).convert_alpha()
        self.image_right = pygame.transform.scale_by(self.image_right, 3)
        self.rect_right = self.image_right.get_rect()
        self.initiate_animation_right()

    def initiate_animation_right(self):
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
            os.path.join(current_directory, 'Graphics', 'sword right', 'pixil-frame-7.png')).convert_alpha())
        self.sprite_list_right.append(pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'sword right', 'pixil-frame-8.png')).convert_alpha())
        self.sprite_list_right.append(pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'sword right', 'pixil-frame-9.png')).convert_alpha())
        self.sprite_list_right.append(pygame.image.load(
            os.path.join(current_directory, 'Graphics', 'sword right', 'pixil-frame-10.png')).convert_alpha())
    
    def get_right_sprite(self):
        return self.sprite_list_right[self.current_sprite]
