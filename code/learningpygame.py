import pygame
import os
os.environ["PYGAME_DETECT_AVX2"] = "1"
pygame.init()
win = pygame.display.set_mode((1920,1080), pygame.FULLSCREEN)
run = True
x = 50
y = 50
width = 40
height = 60
vel = 5
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    keys = pygame.key.get_pressed()
    if keys[pygame.K_a] and x> 0:
        x-=vel 
    if keys[pygame.K_d] and x< (1920-width):
        x+=vel
    if keys[pygame.K_w] and y> 0:
        y-=vel
    if keys[pygame.K_s] and y < (1080-height):
        y+=vel
    win.fill((0,0,0))
    pygame.draw.rect(win, (255,0,0), (x,y,width,height))
    pygame.display.update()  
pygame.quit()