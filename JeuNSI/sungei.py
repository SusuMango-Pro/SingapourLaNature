import pygame
import sys
import random
from jumpanimation import PlayerJump
from button import Button


pygame.init()

SCREEN = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Sungei Buloh")

def get_font(size):
    return pygame.font.Font("assets/font.ttf", size)

font = get_font(40)

def LEVEL1():
    global score
    clock = pygame.time.Clock()
    # Pipes
    pipe_x = 1280
    pipe_width = 80
    gap = 200
    pipe_top_height = 250
    pipe_speed = 5

    score = 0
    pipe_passed = False
    game_over = False

    # Sprite joueur
    moving_sprites = pygame.sprite.Group()
    player = PlayerJump(100, 360)
    moving_sprites.add(player)

    #BOUTON RETOUR

    while True:
    
        MENU_MOUSE_POS = pygame.mouse.get_pos()
        clock.tick(60)
        SCREEN.fill("skyblue")

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not game_over:
                    player.jump()
                if event.key == pygame.K_r and game_over:
                    return LEVEL1()

        if not game_over:
            # Mouvement des pipes
            pipe_x -= pipe_speed
            if pipe_x < -pipe_width:
                pipe_x = 1280
                pipe_top_height = random.randint(150, 350)
                pipe_passed = False
                
        # Increase score when player passes the pipe
        if not pipe_passed and pipe_x + pipe_width < player.rect.left:
            score += 1
            pipe_passed = True


        # Pipes rectangles
        top_pipe = pygame.Rect(pipe_x, 0, pipe_width, pipe_top_height)
        bottom_pipe = pygame.Rect(
            pipe_x,
            pipe_top_height + gap,
            pipe_width,
            720
        )

        pygame.draw.rect(SCREEN, "darkgreen", top_pipe)
        pygame.draw.rect(SCREEN, "darkgreen", bottom_pipe)

        # Update & draw sprites
        moving_sprites.update()
        moving_sprites.draw(SCREEN)

        # Collision
        if player.rect.colliderect(top_pipe) or player.rect.colliderect(bottom_pipe):
            game_over = True
        
        if player.rect.top <= 0 or player.rect.bottom >= 720:
            game_over = True

        # Score
        pygame.draw.rect(SCREEN, (0, 0, 0), (10, 10, 220, 60))
        score_text = font.render(f"Score : {score}", True, (255, 255, 255))
        SCREEN.blit(score_text, (20, 20))

        if game_over:
            over_text = font.render("Press R to restart", True, "red")
            SCREEN.blit(over_text, (450, 320))


        pygame.display.update()










        