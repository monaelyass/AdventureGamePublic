from settings import *

class Button:
    def __init__(self, b_pic, x_pos, y_pos, width, height):
        self.b_pic = b_pic
        self.x_pos = x_pos
        self.y_pos = y_pos
        self.width = width
        self.height = height

    def draw(self, display):
        b_pic = pygame.image.load(self.b_pic)
        # Using the button picture it puts it on the surface b_pic and loads it on the position given, x_pos and y_pos
        display.blit(b_pic, (self.x_pos, self.y_pos))

    def is_hovering(self, mouse_pos) -> bool:
        pass

    def is_clicked(self, mouse_pos) -> bool:
        x, y = mouse_pos()
        # Creates the rectangle where you have to click for the button to work. Has to be within the domain and range
        return self.x_pos <= x <= self.x_pos + self.width and self.y_pos <= y <= self.y_pos + self.height
