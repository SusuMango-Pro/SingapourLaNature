import pygame
import sys
from button import Button
from sungei import LEVEL1
from zoo import LEVEL2

pygame.init()
SCREEN = pygame.display.set_mode((1280, 720))
def get_font(size):
    return pygame.font.Font("assets/font.ttf", size)
font1 = get_font(30)
text_LEVEL1= font1.render("SUNGEI BULOH", True, "#4a6741")
text_LEVEL2 = font1.render("SINGAPORE ZOO", True, "#4a6741" )
text_LEVEL3 = font1.render("SENTOSA REEF", True, "#4a6741" )

sungei = Button(image=pygame.image.load("assets/marker.png"), pos=(295, 230), 
                text_input="", font=get_font(75), base_color="#18af0dc1", hovering_color="White")

zoo = Button(image=pygame.image.load("assets/marker.png"), pos=(520, 158), 
                text_input="", font=get_font(75), base_color="#18af0dc1", hovering_color="White")

sentosa = Button(image=pygame.image.load("assets/marker.png"), pos=(621, 527), 
                text_input="", font=get_font(75), base_color="#18af0dc1", hovering_color="White")

def PLAY_MENU():
    while True:
        MENU_MOUSE_POS = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if sungei.checkForInput(MENU_MOUSE_POS):
                    LEVEL1()
                if zoo.checkForInput(MENU_MOUSE_POS):
                    LEVEL2()
                if sentosa.checkForInput(MENU_MOUSE_POS):
                    print("click")

        SCREEN.fill("black")
        SCREEN.blit(pygame.image.load("assets/SingaporeMap.png"), (0, 0))
        SCREEN.blit(text_LEVEL1, (295, 210))
        SCREEN.blit(text_LEVEL2, (550, 175))
        SCREEN.blit(text_LEVEL3, (640, 540))
        #Change color section
        sungei.changeColor(MENU_MOUSE_POS)
        zoo.changeColor(MENU_MOUSE_POS)
        sentosa.changeColor(MENU_MOUSE_POS)
        #Update section
        sungei.update(SCREEN)
        zoo.update(SCREEN)
        sentosa.update(SCREEN)


        
        pygame.display.update()
        






    