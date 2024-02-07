import pygame
import os
os.environ["PYGAME_DETECT_AVX2"] = "1"
pygame.init()
gameDisplay = pygame.display.set_mode((1920,1080), pygame.FULLSCREEN)
run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
pygame.quit()