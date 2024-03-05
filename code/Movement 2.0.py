import pygame
import math

pygame.init()

run = True

#window properties
win_width = 500
win_length = 500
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
FPS = 100
clock = pygame.time.Clock()

guy = pygame.image.load("L1.png").convert_alpha()

walkRight = [pygame.image.load('R1.png'), pygame.image.load('R2.png'), pygame.image.load('R3.png'), pygame.image.load('R4.png'), pygame.image.load('R5.png'), pygame.image.load('R6.png'), pygame.image.load('R7.png'), pygame.image.load('R8.png'), pygame.image.load('R9.png')]
walkLeft = [pygame.image.load('L1.png'), pygame.image.load('L2.png'), pygame.image.load('L3.png'), pygame.image.load('L4.png'), pygame.image.load('L5.png'), pygame.image.load('L6.png'), pygame.image.load('L7.png'), pygame.image.load('L8.png'), pygame.image.load('L9.png')]
standing = pygame.image.load('standing.png')

right =False
left = False
walking = 0

def window():
    global walking
    win.fill((0, 0, 0))

    if walking + 1 >= 27:
        walking = 0
    if right:
        win.blit(walkRight[walking//3], (x,y))
        walking +=1
    elif left:
        win.blit(walkLeft[walking//3], (x,y))
        walking +=1
    else:
        win.blit(standing, (x,y))
    pygame.display.flip()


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
        right = True
        left = False
    elif key[pygame.K_a] and x > 0:
        x -= speed*dt
        right = False
        left = True
    else:
        right = False
        left = False
        walking = 0
    window()
