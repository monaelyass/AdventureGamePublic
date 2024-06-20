from sprites import *
class Inventory:
    def __init__(self,Player):
        self.player = Player
    def inv_screen(Player):
        display.blit(inventory_sprites["inventory_ui"],(0,0)) #if a blit is lower in the function it will display over top the previous assets
        if Player.melee_upgrade == True:
            display.blit(inventory_sprites["melee"],(130,84))
        if Player.firerate_upgrade == True:
            display.blit(inventory_sprites["fire"],(130,429))
        if Player.speed == 95:
            display.blit(inventory_sprites["speed"],(130,255))
        if Player.max_health>3:    
            display.blit(inventory_sprites["heart"],(537,333))
        if Player.life >1:
            display.blit(inventory_sprites["second_chance"],(537,162)) 