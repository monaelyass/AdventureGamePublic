import pygame
import math

pygame.init()

run = True

#window properties
win_width = 1024
win_length = 576
win = pygame.display.set_mode((win_width, win_length))
pygame.display.set_caption("Movement Test")

#dimensions of object and movement values
height = 50
width = 50
speed = 45
hyp = math.sqrt((speed**2)/2)

#starting position of object
x = 250
y = 250

#delta time
FPS = 60
clock = pygame.time.Clock()

while run:
    dt = clock.tick(FPS) / 100 #ensuring same results for FPS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
#movement on press
    key = pygame.key.get_pressed()
    if key[pygame.K_w] and key[pygame.K_d] and y > 0 and  x < (win_width - width):
        y -= hyp*dt
        x += hyp*dt
    elif key[pygame.K_w] and key[pygame.K_a] and y > 0 and   x > 0:
        y -= hyp*dt
        x-= hyp*dt
    elif key[pygame.K_s] and key[pygame.K_d] and y < (win_length - height) and  x < (win_width - width):
        y += hyp*dt
        x += hyp*dt
    elif key[pygame.K_s] and key[pygame.K_a] and y < (win_length - height) and  x > 0:
        y += hyp*dt
        x -= hyp*dt
    elif key[pygame.K_w] and y > 0:
        y -= speed*dt
    elif key[pygame.K_s] and y < (win_length - height):
        y += speed*dt
    elif key[pygame.K_d] and x < (win_width - width):
        x += speed*dt
    elif key[pygame.K_a] and x > 0:
        x -= speed*dt


    win.fill((0, 0, 0))
    pygame.draw.rect(win, (250, 250, 250), pygame.Rect(x, y, width, height))
    pygame.display.flip()