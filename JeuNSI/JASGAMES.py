import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 900, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("SG Nature App")

font = pygame.font.SysFont(None, 32)
big_font = pygame.font.SysFont(None, 42)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (70, 130, 180)
LIGHT_BLUE = (100, 160, 210)

clock = pygame.time.Clock()

questions = [
    ("How many reported cases of dengue are there every week in Singapore?",
     ["A. 5-10", "B. 10-20", "C. 30-50"], "c"),
    ("Which is the oldest nature reserve in Singapore?",
     ["A. Bukit Timah Nature Reserve", "B. East Coast Park", "C. Gardens by the Bay"], "a"),
]

def draw_text(text, x, y, font_used=font):
    img = font_used.render(text, True, BLACK)
    screen.blit(img, (x, y))

# ================== QUIZ FUNCTION ==================
def quiz():
    score = 0
    q_index = 0
    feedback = ""
    running = True

    while running:
        screen.fill(WHITE)

        if q_index < len(questions):
            q, options, correct = questions[q_index]

            draw_text(f"Question {q_index + 1}", 20, 20, big_font)
            draw_text(q, 20, 80)

            for i, opt in enumerate(options):
                draw_text(opt, 40, 140 + i * 40)

            draw_text("Press A, B or C", 20, 300)
            draw_text(feedback, 20, 340)

        else:
            draw_text("Quiz Finished!", 360, 160, big_font)
            draw_text(f"Score: {score}/20", 380, 220)
            draw_text("Press ESC to return to menu", 300, 280)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if q_index < len(questions):
                    if event.key in [pygame.K_a, pygame.K_b, pygame.K_c]:
                        answer = chr(event.key)
                        if answer == correct:
                            score += 10
                            feedback = "Correct!"
                        else:
                            feedback = "Wrong!"
                        q_index += 1
                else:
                    if event.key == pygame.K_ESCAPE:
                        running = False

        pygame.display.flip()
        clock.tick(60)

# ================== MENU FUNCTION ==================
def menu():
    button_rect = pygame.Rect(350, 220, 200, 60)

    while True:
        screen.fill(WHITE)
        draw_text("SG Nature App", 350, 120, big_font)

        mouse_pos = pygame.mouse.get_pos()
        mouse_click = pygame.mouse.get_pressed()

        if button_rect.collidepoint(mouse_pos):
            pygame.draw.rect(screen, LIGHT_BLUE, button_rect)
            if mouse_click[0]:
                quiz()  # 👈 CALL THE QUIZ FUNCTION
        else:
            pygame.draw.rect(screen, BLUE, button_rect)

        draw_text("Start Quiz", 395, 240)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        pygame.display.flip()
        clock.tick(60)

# ================== START PROGRAM ==================
menu()
