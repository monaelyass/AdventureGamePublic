from settings import *

class Button:
    def __init__(self, image, x, y, width, height, hov_img, shop):
        self.image = image
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.rect = pygame.Rect(x, y, width, height)
        self.hovered = False
        self.hov_img = hov_img
        self.shop = False

    def is_hovering(self):
#----------- Check if mouse is over the button--------------
        if self.rect.collidepoint(pygame.mouse.get_pos()):
            self.hovered = True
        else:
            self.hovered = False
        
    def is_clicked(self, mouse_pos):
#--------Creates the rectangle where you have to click for the button to work. Has to be within the domain and range
         return pygame.Rect.collidepoint(self.rect, mouse_pos())        

    def draw(self, surface):
#-------Calling the function here so we don't have to call it every time before drawing the button in menu function
        self.is_hovering()
        b_pic = pygame.image.load(self.image)
        hov_pic = pygame.image.load(self.hov_img)
        if self.shop == False:

            if self.hovered:
#-----------Draw the button with a slight offset when hovered--------------------------------
                surface.blit(hov_pic, (self.rect.x - 3, self.rect.y - 3))
            else:
#-----------Draw the button back in original position----------------------------
                surface.blit(b_pic, (self.rect.x, self.rect.y))
        if self.shop == True:
            surface.blit(b_pic, (self.rect.x, self.rect.y))
