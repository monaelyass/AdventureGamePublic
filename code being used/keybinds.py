from settings import *
from button import Button

class Volume(Button):
    def __init__(self):
        super().__init__()
        self.volume = 0.5
        pygame.mixer.init()





