import pygame
import sys
import random
from jumpanimation import PlayerJump
from button import Button

pygame.init()
SCREEN = pygame.display.set_mode((1280, 720))

def LEVEL2():
    clock = pygame.time.Clock()
    SCREEN.fill("skyblue")
    while True:
        MENU_MOUSE_POS = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            
        pygame.display.update()