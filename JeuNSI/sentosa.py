import pygame
import sys
import random
import math

pygame.init()

SCREEN = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Sungei Buloh")

def get_font(size):
    return pygame.font.Font("assets/font.ttf", size)

font = get_font(28)
small_font = get_font(18)

# ---------- Helpers ----------
def make_stars(n, w, h):
    stars = []
    for _ in range(n):
        stars.append({
            "x": random.randint(0, w - 1),
            "y": random.randint(0, h - 1),
            "sw": random.randint(1, 4)
        })
    return stars

def draw_stars(screen, stars):
    for s in stars:
        pygame.draw.circle(screen, (250, 250, 210), (s["x"], s["y"]), s["sw"])

def draw_ground(screen, h, w):
    # top ground bar (like your rect(0,0,width,h))
    pygame.draw.rect(screen, (181, 101, 29), (0, 0, w, h))  # "lightBrown-ish"

def clamp_angle_deg(a):
    # keep angle reasonable
    while a < -180:
        a += 360
    while a > 180:
        a -= 360
    return a

# ---------- Cannon Class ----------
class Cannon:
    def __init__(self, x, ground_h, w, h, color, left_key, right_key, shoot_key, side="left"):
        self.x = x
        self.ground_h = ground_h
        self.w = w
        self.h = h
        self.color = color

        # In your p5 code, you start at a=90 and rotate().
        # We'll store angle in degrees, 0 = pointing right, -90 = up.
        # Start pointing up-ish:
        self.angle = -90

        self.left_key = left_key
        self.right_key = right_key
        self.shoot_key = shoot_key

        self.shooting = False
        self.laser_color = (139, 0, 139)  # darkMagenta
        self.barrel_color = (240, 255, 255)  # honeyDew

        self.side = side

    def aim(self, keys):
        if keys[self.left_key]:
            self.angle += 1
        if keys[self.right_key]:
            self.angle -= 1
        self.angle = clamp_angle_deg(self.angle)

    def update_shoot(self, keys):
        self.shooting = keys[self.shoot_key]

    def get_base_pos(self):
        # Similar to translate(self.x+self.w/2, self.y+self.h)
        # We'll place cannon "body" under top bar
        body_x = self.x
        body_y = self.ground_h  # starts right under the top bar
        base_x = body_x + self.w // 2
        base_y = body_y + self.h
        return body_x, body_y, base_x, base_y

    def draw(self, screen):
        body_x, body_y, base_x, base_y = self.get_base_pos()

        # body rectangle
        pygame.draw.rect(screen, self.color, (body_x, body_y, self.w, self.h), border_radius=6)

        # base circle (like circle(0,0,self.w))
        pygame.draw.circle(screen, self.color, (base_x, base_y), self.w // 2)

        # barrel line: from base to barrel end
        length = self.w // 2
        rad = math.radians(self.angle)
        end_x = base_x + int(math.cos(rad) * length)
        end_y = base_y + int(math.sin(rad) * length)

        pygame.draw.line(screen, self.barrel_color, (base_x, base_y), (end_x, end_y), 10)

        # laser line when shooting: from barrel end to far away
        if self.shooting:
            laser_len = 1400
            laser_end_x = end_x + int(math.cos(rad) * laser_len)
            laser_end_y = end_y + int(math.sin(rad) * laser_len)
            pygame.draw.line(screen, self.laser_color, (end_x, end_y), (laser_end_x, laser_end_y), 6)

# ---------- LEVEL3 ----------
def LEVEL3():
    clock = pygame.time.Clock()

    W, H = SCREEN.get_width(), SCREEN.get_height()
    ground_h = 10

    stars = make_stars(100, W, H)

    # Left cannon (crimson): A/D aim, W shoot
    c1 = Cannon(
        x=25,
        ground_h=ground_h,
        w=50,
        h=75,
        color=(220, 20, 60),              # crimson
        left_key=pygame.K_a,
        right_key=pygame.K_d,
        shoot_key=pygame.K_w,
        side="left"
    )

    # Right cannon (darkSlateBlue): Left/Right aim, Up shoot
    c2 = Cannon(
        x=W - 25 - 50,
        ground_h=ground_h,
        w=50,
        h=75,
        color=(72, 61, 139),              # darkSlateBlue
        left_key=pygame.K_LEFT,
        right_key=pygame.K_RIGHT,
        shoot_key=pygame.K_UP,
        side="right"
    )

    frame_count = 0

    # Title text lines (copied idea from your p5)
    title_1 = "A bunch of animals from Madagascar found a boat and sailed away!! Help teleport them back to their home."
    title_2 = "Press A / D to aim the crimson cannon and W to shoot"
    title_3 = "Press LEFT / RIGHT to aim the dark slate cannon and UP to shoot"

    while True:
        clock.tick(60)
        frame_count += 1

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        keys = pygame.key.get_pressed()

        # Update cannons
        c1.aim(keys)
        c2.aim(keys)
        c1.update_shoot(keys)
        c2.update_shoot(keys)

        # Draw background
        SCREEN.fill((100, 149, 237))  # cornflowerBlue-ish

        draw_stars(SCREEN, stars)
        draw_ground(SCREEN, ground_h, W)

        c1.draw(SCREEN)
        c2.draw(SCREEN)

        # Title text for first ~500 frames
        if frame_count < 500:
            # bottom centered text
            t1 = small_font.render(title_1, True, (255, 255, 255))
            t2 = small_font.render(title_2, True, (220, 20, 60))
            t
