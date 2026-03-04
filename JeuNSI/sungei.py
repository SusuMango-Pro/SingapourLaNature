import pygame
import sys
import random
from jumpanimation import PlayerJump

pygame.init()
SCREEN = pygame.display.set_mode((1280, 720))

def get_font(size):
    return pygame.font.SysFont("comicsansms", size, bold=True)

font = get_font(36)

def LEVEL1():
    clock = pygame.time.Clock()
    pipe_x = 1280
    pipe_width = 80
    gap = 200
    pipe_top_height = 250
    pipe_speed = 5
    score = 0
    pipe_passed = False
    game_over = False

    moving_sprites = pygame.sprite.Group()
    player = PlayerJump(100, 360)
    moving_sprites.add(player)

    while True:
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
                if event.key == pygame.K_ESCAPE:
                    return

        if not game_over:
            pipe_x -= pipe_speed
            if pipe_x < -pipe_width:
                pipe_x = 1280
                pipe_top_height = random.randint(150, 350)
                pipe_passed = False

        if not pipe_passed and pipe_x + pipe_width < player.rect.left:
            score += 1
            pipe_passed = True

        top_pipe    = pygame.Rect(pipe_x, 0, pipe_width, pipe_top_height)
        bottom_pipe = pygame.Rect(pipe_x, pipe_top_height + gap, pipe_width, 720)

        pygame.draw.rect(SCREEN, "darkgreen", top_pipe)
        pygame.draw.rect(SCREEN, "darkgreen", bottom_pipe)

        moving_sprites.update()
        moving_sprites.draw(SCREEN)

        # Shrunk hitbox — smaller than the full sprite rect to ignore transparent edges
        margin = 10
        hitbox = player.rect.inflate(-margin * 2, -margin * 2)

        if hitbox.colliderect(top_pipe) or hitbox.colliderect(bottom_pipe):
            game_over = True
        if player.rect.top <= 0 or player.rect.bottom >= 720:
            game_over = True

        # Score box
        pygame.draw.rect(SCREEN, (0, 0, 0), (10, 10, 200, 55))
        score_text = font.render(f"Score: {score}", True, (255, 255, 255))
        SCREEN.blit(score_text, (20, 15))

        # ESC hint
        SCREEN.blit(get_font(16).render("ECHAP = retour", True, (50, 50, 50)), (1070, 15))

        if game_over:
            over_text = font.render("Game Over!  R = restart  ECHAP = carte", True, "red")
            SCREEN.blit(over_text, (230, 320))

        pygame.display.update()