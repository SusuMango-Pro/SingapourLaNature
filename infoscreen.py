import pygame
import sys
from button import Button

pygame.init()
SCREEN = pygame.display.set_mode((1280, 720))

def get_font(size):
    return pygame.font.Font("assets/font.ttf", size)

# ---------------------------------------------------------------------------
# Data for each location
# ---------------------------------------------------------------------------
LOCATION_DATA = {
    "sungei": {
        "name": "Sungei Buloh Wetland Reserve",
        "image": "assets/sungei_info.png",   # put your photo here
        "facts": [
            "Singapore's first ASEAN Heritage Park.",
            "Home to migratory birds from Siberia & China.",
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
}

# ---------------------------------------------------------------------------
# Helper: wrap long text into lines that fit a max width
# ---------------------------------------------------------------------------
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

# ---------------------------------------------------------------------------
# Info screen
# ---------------------------------------------------------------------------
def show_info(location_key, game_func):
    """
    Displays info about a location, then lets the player either
    start the game or go back to the map.

    location_key : "sungei" | "zoo" | "sentosa"
    game_func    : the LEVEL function to call when Play is pressed
    """
    data = LOCATION_DATA[location_key]

    title_font   = get_font(36)
    fact_font    = get_font(18)
    small_font   = get_font(14)

    # Try to load location image; fall back to a coloured rectangle
    try:
        location_img = pygame.image.load(data["image"]).convert()
        location_img = pygame.transform.scale(location_img, (420, 280))
        has_img = True
    except Exception:
        has_img = False

    # Buttons
    PLAY_BUTTON = Button(
        image=pygame.image.load("assets/mainmenubutton.png"),
        pos=(960, 580),
        text_input="PLAY",
        font=get_font(50),
        base_color="#18af0dc1",
        hovering_color="White"
    )
    BACK_BUTTON = Button(
        image=pygame.image.load("assets/mainmenubutton.png"),
        pos=(320, 580),
        text_input="BACK",
        font=get_font(50),
        base_color="#18af0dc1",
        hovering_color="White"
    )

    clock = pygame.time.Clock()

    while True:
        clock.tick(60)
        MOUSE_POS = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if PLAY_BUTTON.checkForInput(MOUSE_POS):
                    game_func()   # launch the game
                    return        # come back to info after game ends
                if BACK_BUTTON.checkForInput(MOUSE_POS):
                    return        # return to map

        # ---- Background ----
        SCREEN.blit(pygame.image.load("assets/SgMapBlurred.png"), (0, 0))

        # Semi-transparent panel
        panel = pygame.Surface((1200, 480), pygame.SRCALPHA)
        panel.fill((0, 0, 0, 160))
        SCREEN.blit(panel, (40, 40))

        # ---- Location image (left side) ----
        if has_img:
            SCREEN.blit(location_img, (60, 80))
        else:
            pygame.draw.rect(SCREEN, (30, 80, 50), (60, 80, 420, 280))
            no_img = small_font.render("[ No image found ]", True, (200, 200, 200))
            SCREEN.blit(no_img, (160, 210))

        # ---- Title ----
        title_surf = title_font.render(data["name"], True, (255, 255, 255))
        SCREEN.blit(title_surf, (510, 80))

        # ---- Facts ----
        y = 140
        for i, fact in enumerate(data["facts"]):
            bullet = f"• {fact}"
            lines = wrap_text(bullet, fact_font, 680)
            for line in lines:
                fact_surf = fact_font.render(line, True, (220, 255, 200))
                SCREEN.blit(fact_surf, (510, y))
                y += 30
            y += 6   # small gap between facts

        # ---- Buttons ----
        PLAY_BUTTON.changeColor(MOUSE_POS)
        BACK_BUTTON.changeColor(MOUSE_POS)
        PLAY_BUTTON.update(SCREEN)
        BACK_BUTTON.update(SCREEN)

        pygame.display.update()