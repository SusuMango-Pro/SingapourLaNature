import pygame
import sys
from button import Button

pygame.init()
SCREEN = pygame.display.set_mode((1280, 720))

try:
    CURSOR_IMG = pygame.transform.scale(
        pygame.image.load("assets/SpriteJump/Bird1.png").convert_alpha(), (50, 50)
    )
except:
    CURSOR_IMG = None

def get_font_info(size, bold=False):
    return pygame.font.SysFont("timesnewroman", size, bold=bold)

def get_font_button(size):
    return pygame.font.SysFont("comicsansms", size, bold=True)

LOCATION_DATA = {
    "sungei": {
        "name": "Sungei Buloh Wetland Reserve",
        "image": "assets/sungei_info.png",
        "facts": [
            "Singapore's first ASEAN Heritage Park.",
            "Home to migratory birds from Siberia and China.",
            "Over 140 species of birds recorded here.",
            "Estuarine crocodiles live in its waterways.",
            "Covers 202 hectares of mangrove wetlands.",
        ],
    },
    "zoo": {
        "name": "Singapore Zoo",
        "image": "assets/zoo_info.png",
        "facts": [
            "Opened in 1973 on the shores of Mandai Lake.",
            "Home to over 2,400 animals across 300 species.",
            "Famous for its open, moat-based enclosures.",
            "Part of the Mandai Wildlife Reserve cluster.",
            "One of the best zoos in the world.",
        ],
    },
    "sentosa": {
        "name": "Sentosa Island & Coral Reef",
        "image": "assets/sentosa_info.png",
        "facts": [
            "Sentosa means 'peace and tranquility' in Malay.",
            "Home to the Sisters' Islands Marine Park.",
            "Over 250 species of hard coral found nearby.",
            "Singapore's only seahorse sanctuary is here.",
            "The reef stretches along the south coast.",
        ],
    },
    "bukit": {
        "name": "Bukit Timah Nature Reserve",
        "image": "assets/bukit_info.png",
        "facts": [
            "Singapore's highest hill at 163.63 metres.",
            "One of the world's richest small forest patches.",
            "Home to more tree species than all of North America.",
            "Wild boars, pythons and eagles live here.",
            "Covers 163 hectares of primary rainforest.",
        ],
    },
}

def wrap_text(text, font, max_width):
    words = text.split(" ")
    lines = []
    current = ""
    for word in words:
        test = current + (" " if current else "") + word
        if font.size(test)[0] <= max_width:
            current = test
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines

def show_info(location_key, game_func):
    data = LOCATION_DATA[location_key]

    title_font = get_font_info(32, bold=True)
    fact_font  = get_font_info(22)
    small_font = get_font_info(17)

    try:
        location_img = pygame.image.load(data["image"]).convert()
        location_img = pygame.transform.scale(location_img, (420, 280))
        has_img = True
    except Exception:
        has_img = False

    PLAY_BUTTON = Button(
        image=pygame.image.load("assets/mainmenubutton.png"),
        pos=(960, 580),
        text_input="JOUER",
        font=get_font_button(32),
        base_color="#18af0dc1",
        hovering_color="White"
    )
    BACK_BUTTON = Button(
        image=pygame.image.load("assets/mainmenubutton.png"),
        pos=(320, 580),
        text_input="RETOUR",
        font=get_font_button(32),
        base_color="#18af0dc1",
        hovering_color="White"
    )

    clock = pygame.time.Clock()
    bg = pygame.image.load("assets/SgMapBlurred.png")

    while True:
        clock.tick(60)
        MOUSE_POS = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if PLAY_BUTTON.checkForInput(MOUSE_POS):
                    game_func()
                    return
                if BACK_BUTTON.checkForInput(MOUSE_POS):
                    return

        SCREEN.blit(bg, (0, 0))

        panel = pygame.Surface((1200, 480), pygame.SRCALPHA)
        panel.fill((0, 0, 0, 160))
        SCREEN.blit(panel, (40, 40))

        if has_img:
            SCREEN.blit(location_img, (60, 100))
        else:
            pygame.draw.rect(SCREEN, (30, 80, 50), (60, 100, 420, 280))
            no_img = small_font.render("[ No image found ]", True, (200, 200, 200))
            SCREEN.blit(no_img, (160, 230))

        title_surf = title_font.render(data["name"], True, (255, 255, 255))
        SCREEN.blit(title_surf, (510, 80))

        y = 145
        for fact in data["facts"]:
            bullet = f"•  {fact}"
            lines = wrap_text(bullet, fact_font, 680)
            for line in lines:
                SCREEN.blit(fact_font.render(line, True, (220, 255, 200)), (510, y))
                y += 32
            y += 8

        PLAY_BUTTON.changeColor(MOUSE_POS)
        BACK_BUTTON.changeColor(MOUSE_POS)
        PLAY_BUTTON.update(SCREEN)
        BACK_BUTTON.update(SCREEN)

        if CURSOR_IMG:
            mx, my = pygame.mouse.get_pos()
            SCREEN.blit(CURSOR_IMG, (mx - 25, my - 25))

        pygame.display.update()