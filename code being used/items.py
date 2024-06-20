from settings import *
from sprites import drops_sprites
import random

# handles and plays the sound effect for the items
def sound_effect(name, sound, vol):
    name = pygame.mixer.Sound(os.path.join(current_directory, 'SFX', sound))
    name.set_volume(vol)
    name.play()


# A bunch of definitions for what each item does for the player
# The heart gives the player 1 heart back, if they are max health it gives 10 coins
def heart_pickup(player):
    if player.health < player.max_health:
        sound_effect("heart pickup", "Pilot heart pickup.mp3", 10)
        player.health += 1
    else:
        sound_effect("item pickup", "Point pickup.mp3", 1)
        player.coins += 10


# The coin gives the player 50 coins
def coin_pickup(player):
    sound_effect("item pickup", "Point pickup.mp3", 1)
    player.coins += 50


# The gem gives the player 1 gem
def gem_pickup(player):
    sound_effect("item pickup", "Point pickup.mp3", 1)
    player.gems += 1


# This class handles things that can be dropped and picked up by enemies
class Drop(pygame.sprite.Sprite):
    def __init__(self, x, y, item_type):
        super().__init__()
        self.percentage = [True, False]
        self.spawning = random.choice(self.percentage)
        self.type = item_type
        self.image = drops_sprites[item_type]
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)

    # Depending on what item is picked up it does runs the appropriate function
    def pick_up(self, player):
        if self.type == 'heart':
            heart_pickup(player)
        elif self.type == 'coin':
            coin_pickup(player)
        elif self.type == 'gem':
            gem_pickup(player)
