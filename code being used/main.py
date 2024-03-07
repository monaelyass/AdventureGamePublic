from settings import *
import sys
from player import Player
from level import Level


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

    def is_clicked(self, mouse_pos) -> bool:
        x, y = mouse_pos()
        # Creates the rectangle where you have to click for the button to work. Has to be within the domain and range
        return self.x_pos <= x <= self.x_pos + self.width and self.y_pos <= y <= self.y_pos + self.height


mouse_pos = pygame.mouse.get_pos

# Menu loop to check while its true, opens a new menu loop and ends this one if the next menu button is clicked

def main_menu():
    menu = True
    while menu:
        # defines and calls all the buttons in this menu
        b_img = pygame.transform.scale(pygame.image.load(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'main menu draft.png')), (1024, 576))

        display.blit(b_img, (0, 0))
<<<<<<< Updated upstream

=======
        
>>>>>>> Stashed changes
        # Draw buttons
        play_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'play button.png'), 28, 170,
                             225, 102)
        play_button.draw(display)

        options_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'options button.png'), 29,
                                317, 350, 103)
        options_button.draw(display)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.QUIT
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if play_button.is_clicked(mouse_pos):
                    menu = False
                    play_menu()
                if options_button.is_clicked(mouse_pos):
                    menu = False
                    options()
        pygame.display.flip()


def play_menu():
    menu2 = True
    while menu2:
        display.blit(pygame.image.load(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'new menu2.png')),
                     (0, 0))

        play2_button = Button(
            os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'enter the dungeons button.png'), 31, 23, 538,
            198)
        play2_button.draw(display)

        gem_shop_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'gem shop button.png'), 26,
                                 259, 445, 103)
        gem_shop_button.draw(display)

        back_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'back button.png'), 476, 475,
                             98, 83)
        back_button.draw(display)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.QUIT
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if play2_button.is_clicked(mouse_pos):
                    menu2 = False
                if gem_shop_button.is_clicked(mouse_pos):
                    menu2 = False
                    gem_shop()
                if back_button.is_clicked(mouse_pos):
                    menu2 = False
                    main_menu()

        pygame.display.flip()


def gem_shop():
    gshop = True
    while gshop:
        display.blit(pygame.image.load(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'gem shop.png')),
                     (0, 0))

        back_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'back button.png'), 867, 463,
                             98, 83)
        back_button.draw(display)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.QUIT
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if back_button.is_clicked(mouse_pos):
                    gshop = False
                    play_menu()
        pygame.display.flip()


def options():
    display.fill((200, 200, 200))
    pygame.display.update()


def tutorial():
    pass


main_menu()
class Game:
    def __init__(self):
        pygame.init()
        # self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        display.fill("black")
        self.clock = pygame.time.Clock()
        pygame.display.set_caption("Project Labyrinth")
        self.player = Player([WIDTH/2, HEIGHT/2])
        self.level = Level(1, self.player)
        self.dt = 0.0

    def run(self):
        while True:
            self.dt = self.clock.tick(FPS) / 100  # ensuring same results for FPS
            for sprites in self.level.display():
                display.blit(sprites[0], sprites[1])
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if pygame.key.get_pressed()[pygame.K_ESCAPE]:
                    main_menu()
            for sprites in self.player.displayables:
                display.blit(sprites[0], sprites[1])
            self.player.update(self.dt)
            self.level.update(self.dt)
            pygame.display.update()
            self.clock.tick(FPS)


if __name__ == "__main__":
    game = Game()
    game.run()
