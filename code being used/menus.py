from settings import *
from button import Button
import sys

pygame.mixer.init()

mouse_pos = pygame.mouse.get_pos

#---------------------------Initiating all the buttons here then drawing them on the specific main menu in the menu's loop.

play_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'play button.png'), 780, 200, 227, 103, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'hover play button.png'), False)

options_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'options button.png'), 654, 317, 350, 103, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'hover options button.png'), False)

tutorial_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'tutorial button.png'), 614, 435, 392, 104, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'tutorial button.png'), False)
# 392x104

play2_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'enter the dungeons button.png'), 29, 23, 538, 198, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'hover enter the dungeons button.png'), False)

gem_shop_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'gem shop button.png'), 29, 259, 445, 103, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'hover gem shop button.png'), False)

back_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'back button.png'), 476, 475, 98, 83, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'hover back button.png'), False)

back2_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'back button.png'), 867, 463, 98, 83, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'hover back button.png'), False)


shop_items = ["max_heart", "firerate_up", "speed_up", "bigger_mag", ""]


price = {
    "max heart": 3,   # Make it 15 cost later
    "firerate_up": 5    # Make it 20 
}

for max_heart in shop_items:
    pass

max_heart_button = Button(os.path.join(current_directory, 'Graphics', 'Sprites', 'blue heart.png'), 450, 450, 28, 24, os.path.join(current_directory, 'Graphics', 'Sprites', 'blue heart.png'), True)

bought = []

# Menu loop to check while its true, opens a new menu loop and ends this one if the next menu button is clicked

def button_click_sound():
    button_click_sound = pygame.mixer.Sound(os.path.join(current_directory, 'SFX', 'Button click.mp3'))
    button_click_sound.set_volume(0.5)
    button_click_sound.play()

pygame.mixer.music.load(os.path.join(current_directory, 'SFX', 'Main Menu New Ambiance.mp3'))
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)

def main_menu(player):
    menu = True
    while menu:

        display.blit(pygame.transform.scale(pygame.image.load(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'titlescreennobuttons.png')), (1024, 576)), (0, 0))
        
        # Draw buttons
        play_button.draw(display)

        options_button.draw(display)
        
        tutorial_button.draw(display)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if play_button.is_clicked(mouse_pos):
                    button_click_sound()
                    menu = False
                    play_menu(player)
                if options_button.is_clicked(mouse_pos):
                    button_click_sound()
                    menu = False
                    options(player)
        pygame.display.flip()


def play_menu(player):
    menu2 = True
    while menu2:
        display.blit(pygame.image.load(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'new menu2.png')), (0, 0))

        play2_button.draw(display)

        gem_shop_button.draw(display)

        back_button.draw(display)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if play2_button.is_clicked(mouse_pos):
                    button_click_sound()
                    menu2 = False
                if gem_shop_button.is_clicked(mouse_pos):
                    button_click_sound()
                    menu2 = False
                    gem_shop(player)
                if back_button.is_clicked(mouse_pos):
                    button_click_sound()
                    menu2 = False
                    main_menu(player)

        pygame.display.flip()


def gem_shop(player):
    gshop = True
    while gshop:

        display.blit(pygame.image.load(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'gem shop.png')), (0, 0))

        back2_button.draw(display)

        max_heart_button.draw(display)




        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if back2_button.is_clicked(mouse_pos):
                    button_click_sound()
                    gshop = False
                    play_menu(player)
                for item in shop_items:
                    if item == "max_heart":
                       if max_heart_button.is_clicked(mouse_pos) and player.coins >= 3:
                            player.coins -= 3
                            player.max_health += 1
                            print("max heart is now set to ", player.max_health)
                            shop_items.remove("max_heart")

                    # GEM SHOP
                    # MORE BULLET IN MAG
                    # SPEED UP WHOOT
                    # FIRE RATE UP
                    # Reload Faster
                    # ONCE ALL gem shop upgrades made bullet turns golden


        pygame.display.flip()

def options():
    pass


def tutorial():
    pass
