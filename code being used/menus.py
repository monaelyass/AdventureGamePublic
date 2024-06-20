from settings import *
from button import Button
from weapons import *
import sys

pygame.mixer.init()

mouse_pos = pygame.mouse.get_pos

#---------------------------Initiating all the buttons here then drawing them on the specific main menu in the menu's loop.-------------------------------------------------------------------------------------------------------------------------

play_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'play button.png'), 780, 100, 227, 103, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'hover play button.png'))

resume_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'play button.png'), 780, 435, 227, 103, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'hover play button.png'))

tutorial_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'tutorial button.png'), 614, 317, 392, 104, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'hover tutorial button.png'))

back_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'back button.png'), 867, 463, 98, 83, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'hover back button.png'))

back2_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'back button.png'), 867, 463, 98, 83, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'hover back button.png'))

retry_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'retry button.png'), 30, 439, 290, 114, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'hover retry button.png'))

shop_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'shop button.png'), 367, 439, 290, 114, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'hover shop button.png'))

exit_button = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'exit button.png'), 705, 439, 290, 114, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'hover exit button.png'))

max_heart_upgrade = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'maxheart upgrade.png'), 40, 175, 446, 104, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'maxheart upgrade.png'))

fire_rate_upgrade = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'firerate upgrade.png'), 40, 300, 446, 104, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'firerate upgrade.png'))

move_speed_upgrade = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'movespeed upgrade.png'), 40, 425, 446, 104, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'movespeed upgrade.png'))

melee_size_upgrade = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'meleesize upgrade.png'), 525, 175, 446, 104, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'meleesize upgrade.png'))

second_chance_upgrade = Button(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'second chance.png'), 525, 300, 446, 104, os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'second chance.png'))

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

def upgrade_sound():
    upgrade_sound = pygame.mixer.Sound(os.path.join(current_directory, 'SFX', 'Upgrade sound.mp3'))
    upgrade_sound.set_volume(1)
    upgrade_sound.play()

pygame.mixer.music.load(os.path.join(current_directory, 'SFX', 'Main Menu New Ambiance.mp3'))
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)

# Menu loop to check while its true, opens a new menu loop and ends this one if the next menu button is clicked

def main_menu(Player):
    menu = True
    while menu:
              
        play_button.x = 780
        play_button.y = 300
        play_button.rect.topleft = (play_button.x, play_button.y)
    
        tutorial_button.x = 614
        tutorial_button.y = 435
        tutorial_button.rect.topleft = (tutorial_button.x, tutorial_button.y)


        display.blit(pygame.transform.scale(pygame.image.load(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'titlescreennobuttons.png')), (1024, 576)), (0, 0))
        
        # Draw buttons
        play_button.draw(display)
        
        tutorial_button.draw(display)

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

        pygame.display.flip()


def gem_shop(Player):
    gshop = True
    while gshop:

        display.blit(pygame.transform.scale(pygame.image.load(os.path.join(current_directory, 'Graphics', 'ButtonsMenus', 'gem shop.png')), (1024, 576)), (0, 0))

        move_speed_upgrade.y = 425
        move_speed_upgrade.x = 40
        move_speed_upgrade.rect.topleft = (move_speed_upgrade.x, move_speed_upgrade.y)

        back2_button.draw(display)

        max_heart_upgrade.draw(display)

        move_speed_upgrade.draw(display)

        fire_rate_upgrade.draw(display)

        second_chance_upgrade.draw(display)

        melee_size_upgrade.draw(display)
        
        display.blit(Player.font.render(f'Gems   {Player.gems:01d}', False, (15, 82, 186)), (890, 10))



        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
                
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if back2_button.is_clicked(mouse_pos):
                    button_click_sound ()
                    gshop = False
                    move_speed_upgrade.y = 1
                    move_speed_upgrade.x = 1
                    move_speed_upgrade.rect.topleft = (move_speed_upgrade.x, move_speed_upgrade.y)
                    death_menu(Player)

                #takes the is_clicked function and player loot for if function
                #upgrades player instances in its class based on whats clicked
                if max_heart_upgrade.is_clicked(mouse_pos) and Player.gems >= 1 and Player.max_health < 4:
                    upgrade_sound()
                    Player.gems -= 1
                    Player.max_health += 1
                    print("max heart is now set to ", Player.max_health)

                if move_speed_upgrade.is_clicked(mouse_pos) and Player.speed <= 80 and Player.gems >= 1:
                    upgrade_sound()
                    Player.gems -= 1
                    Player.speed = 95
                    print("faster than light")
                
                if fire_rate_upgrade.is_clicked(mouse_pos) and Player.firerate_upgrade == False and Player.gems >= 1:
                    upgrade_sound()
                    Player.firerate_upgrade = True
                    Player.gems -= 1
                    print("ratta tat tat")

                if second_chance_upgrade.is_clicked(mouse_pos) and Player.second_life and Player.gems >= 3 and Player.life == 1:
                    Player.second_life = False
                    upgrade_sound()
                    Player.gems -= 3
                    Player.life += 1
                    Player.chance = 2
                    print("Back again")

                if melee_size_upgrade.is_clicked(mouse_pos) and Player.melee_upgrade == False and Player.gems >= 1:
                    upgrade_sound()
                    Player.melee_upgrade = True
                    Player.gems -= 1
                    print("bigger sword")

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
                    main_menu(Player)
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
                    gem_shop(Player)
                if retry_button.is_clicked(mouse_pos):
                    button_click_sound()
                    death = False
        pygame.display.flip()

