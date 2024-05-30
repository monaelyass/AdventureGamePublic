from settings import *
from button import Button
import sys

pygame.mixer.init()

mouse_pos = pygame.mouse.get_pos

#---------------------------Initiating all the buttons here then drawing them on the specific main menu in the menu's loop.-------------------------------------------------------------------------------------------------------------------------

play_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'play button.png'), 780, 100, 227, 103, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'hover play button.png'))

resume_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'play button.png'), 780, 435, 227, 103, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'hover play button.png'))

options_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'options button.png'), 100, 10, 350, 104, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'hover options button.png'))

tutorial_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'tutorial button.png'), 614, 317, 392, 104, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'hover tutorial button.png'))

back_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'back button.png'), 867, 463, 98, 83, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'hover back button.png'))

back2_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'back button.png'), 867, 463, 98, 83, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'hover back button.png'))

retry_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'retry button.png'), 30, 439, 290, 114, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'hover retry button.png'))

shop_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'shop button.png'), 367, 439, 290, 114, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'hover shop button.png'))

exit_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'exit button.png'), 705, 439, 290, 114, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'hover exit button.png'))

max_heart_button = Button(os.path.join(current_directory, 'Graphics', 'Sprites', 'blue heart.png'), 450, 450, 28, 24, os.path.join(current_directory, 'Graphics', 'Sprites', 'blue heart.png'))

big_mag_button = Button(os.path.join(current_directory, 'Graphics', 'Sprites', 'blue heart.png'), 200, 200, 28, 24, os.path.join(current_directory, 'Graphics', 'Sprites', 'blue heart.png'))

#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

price = {
    "max heart": 3,   # Make it 15 cost later
    "firerate_up": 5    # Make it 20 
}

def button_click_sound():
    button_click_sound = pygame.mixer.Sound(os.path.join(current_directory, 'SFX', 'Button click.mp3'))
    button_click_sound.set_volume(0.5)
    button_click_sound.play()

pygame.mixer.music.load(os.path.join(current_directory, 'SFX', 'Main Menu New Ambiance.mp3'))
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)

# Menu loop to check while its true, opens a new menu loop and ends this one if the next menu button is clicked

def main_menu(Player, type):
    menu = True
    while menu:
        
        if type == "Start":
        
            play_button.x = 780
            play_button.y = 177
            play_button.rect.topleft = (play_button.x, play_button.y)
        
            tutorial_button.x = 614
            tutorial_button.y = 435
            tutorial_button.rect.topleft = (tutorial_button.x, tutorial_button.y)

            options_button.x = 653
            options_button.y = 307
            options_button.rect.topleft = (options_button.x, options_button.y)

        if type == "Pause":
#-----------Change the positions of the buttons so they're not visible and cannot be clicked if the menu is supposed to be pause menu.            
        
            play_button.x = 780
            play_button.y = 300
            play_button.rect.topleft = (play_button.x, play_button.y)
        
            tutorial_button.x = 1000
            tutorial_button.y = 1000
            tutorial_button.rect.topleft = (tutorial_button.x, tutorial_button.y)

            options_button.x = 653
            options_button.y = 420
            options_button.rect.topleft = (options_button.x, options_button.y)

        display.blit(pygame.transform.scale(pygame.image.load(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'titlescreennobuttons.png')), (1024, 576)), (0, 0))
        
        # Draw buttons
        play_button.draw(display)
        
        tutorial_button.draw(display)

        options_button.draw(display)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if play_button.is_clicked(mouse_pos):
                    button_click_sound()
                    menu = False

                if tutorial_button.is_clicked(mouse_pos):
                    button_click_sound()
                    menu = False
                    tutorial(Player)
                if options_button.is_clicked(mouse_pos):
                    button_click_sound()
                    menu = False
                    options(Player, type) 

        pygame.display.flip()


def gem_shop(Player, menu):
    gshop = True
    while gshop:

        display.blit(pygame.transform.scale(pygame.image.load(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'finito gemshop.png')), (1024, 576)), (0, 0))

        back2_button.draw(display)

        max_heart_button.draw(display)

        big_mag_button.draw(display)
        
        display.blit(Player.font.render(f'Coins   {Player.coins:02d}', False, (255, 215, 0)), (805, 5))
        display.blit(Player.font.render(f'Gems   {Player.gems:01d}', False, (15, 82, 186)), (680, 5))



        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if back2_button.is_clicked(mouse_pos):
                    button_click_sound()
                    gshop = False
                    if menu == "death":
                        death_menu(Player)

                if max_heart_button.is_clicked(mouse_pos) and Player.coins >= 3 and Player.max_health < 4:
                    Player.coins -= 3
                    Player.max_health += 1
                    print("max heart is now set to ", Player.max_health)

                if big_mag_button.is_clicked(mouse_pos) and Player.coins >= 2 and Player.max_ammo <= 13:
                    Player.coins -= 2
                    Player.max_ammo = 13
                    Player.ammo = 13
                    print("huuuuuge mag to 13")

                    # GEM SHOP
                    # MORE BULLET IN MAG
                    # SPEED UP WHOOT
                    # FIRE RATE UP
                    # Reload Faster
                    # ONCE ALL gem shop upgrades made bullet turns golden
        

        pygame.display.flip()
        

def tutorial(Player):
    tut = True
    while tut:

        display.blit(pygame.transform.scale(pygame.image.load(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'tutorial.png')), (1024, 576)), (0, 0))

        back2_button.draw(display)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if back2_button.is_clicked(mouse_pos):
                    button_click_sound()
                    tut = False
                    main_menu(Player, "Start")
        pygame.display.flip()

def options(Player, type):
    options = True
    while options:

        display.blit(pygame.transform.scale(pygame.image.load(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'options menu.png')), (1024, 576)), (0, 0))

        back2_button.draw(display)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if back2_button.is_clicked(mouse_pos):
                    button_click_sound()
                    options = False
                    if type == "Pause":
                        main_menu(Player, "Pause")
                    if type == "Start":
                        main_menu(Player, "Start")

        pygame.display.flip()



def death_menu(Player):
    death = True
    while death:
        display.blit(pygame.transform.scale(pygame.image.load(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'deathscreenblur.png')), (1024, 576)), (0,0))

        retry_button.draw(display)

        shop_button.draw(display)

        exit_button.draw(display)


        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if exit_button.is_clicked(mouse_pos):
                   button_click_sound()
                   sys.exit() 
                if shop_button.is_clicked(mouse_pos):
                    button_click_sound()
                    gem_shop(Player, 'death')
                if retry_button.is_clicked(mouse_pos):
                    button_click_sound()
                    death = False
        pygame.display.flip()