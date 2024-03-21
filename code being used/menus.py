from settings import *
from button import Button
import sys

mouse_pos = pygame.mouse.get_pos

# Menu loop to check while its true, opens a new menu loop and ends this one if the next menu button is clicked

def main_menu():
    menu = True
    while menu:
        # defines and calls all the buttons in this menu
        b_img = pygame.transform.scale(pygame.image.load(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'main menu draft.png')), (1024, 576))

        display.blit(b_img, (0, 0))
        # Draw buttons
        play_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'play button.png'), 28, 170,
                             225, 102)
        play_button.draw(display)

        options_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'options button.png'), 29,
                                317, 350, 103)
        options_button.draw(display)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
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
