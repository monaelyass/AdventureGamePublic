from settings import *

class Button:
    def __init__(self, image, x, y, width, height, hov_img):
        self.image_path = image
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.rect = pygame.Rect(x, y, width, height)
        self.hovered = False
        self.hov_img = hov_img
        self.image = pygame.image.load(image)
        self.hov_img = pygame.image.load(hov_img)

    def is_hovering(self):
#----------- Check if mouse is over the button--------------
        self.hovered = self.rect.collidepoint(pygame.mouse.get_pos())
        
    def is_clicked(self, mouse_pos):
#--------Creates the rectangle where you have to click for the button to work. Has to be within the domain and range
         return pygame.Rect.collidepoint(self.rect, mouse_pos())        

    def draw(self, surface):
#-------Calling the function here so we don't have to call it every time before drawing the button in menu function
        self.is_hovering()
        if self.hovered:
#-----------Draw the button with a slight offset when hovered
            surface.blit(self.hov_img, (self.rect.x - 3, self.rect.y - 3))
        else:
#-----------Draw the button in its original position
            surface.blit(self.image, (self.rect.x, self.rect.y))
