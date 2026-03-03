import pygame
from button import Button
import sys
from playscreen import PLAY_MENU



pygame.init()
SCREEN = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
def get_font(size): # Returns Press-Start-2P in the desired size
    return pygame.font.Font("assets/font.ttf", size)



def main_menu():
    START_BUTTON = Button(image=pygame.image.load("assets/mainmenubutton.png"), pos=(640, 250), 
                    text_input="START", font=get_font(75), base_color="#18af0dc1", hovering_color="White")
    QUIT_BUTTON = Button(image=pygame.image.load("assets/mainmenubutton.png"), pos=(640, 500), 
                    text_input="QUIT", font=get_font(75), base_color="#18af0dc1", hovering_color="White")
    
    while True:
        #Get Mouse Position
        MENU_MOUSE_POS = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if START_BUTTON.checkForInput(MENU_MOUSE_POS):
                    PLAY_MENU()
                if QUIT_BUTTON.checkForInput(MENU_MOUSE_POS):
                    pygame.quit()
                    sys.exit()
        SCREEN.blit(pygame.image.load("assets/SgMapBlurred.png"),(0, 0)) 
        START_BUTTON.changeColor(MENU_MOUSE_POS)
        QUIT_BUTTON.changeColor(MENU_MOUSE_POS)
        START_BUTTON.update(SCREEN)
        QUIT_BUTTON.update(SCREEN)      
        pygame.display.update()



main_menu()
