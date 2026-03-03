import pygame

class PlayerJump(pygame.sprite.Sprite):
    def __init__(self, pos_x, pos_y):
        super().__init__()

        # Chargement des sprites
        self.sprites = [
            pygame.image.load("assets/SpriteJump/Bird1.png").convert_alpha(),
            pygame.image.load("assets/SpriteJump/Bird2.png").convert_alpha(),
            pygame.image.load("assets/SpriteJump/Bird3.png").convert_alpha()
        ]

        self.current_sprite = 0
        self.image = self.sprites[self.current_sprite]

        # Position / hitbox
        self.rect = self.image.get_rect(topleft=(pos_x, pos_y))

        # Physique
        self.velocity = 0
        self.gravity = 0.5
        self.jump_force = -8

        # Animation
        self.animating = False

    def jump(self):
        self.velocity = self.jump_force
        self.animating = True

    def update(self):
        # Gravité
        self.velocity += self.gravity
        self.rect.y += self.velocity

        # Animation de saut
        if self.animating:
            self.current_sprite += 0.25
            if self.current_sprite >= len(self.sprites):
                self.current_sprite = 0
                self.animating = False

        self.image = self.sprites[int(self.current_sprite)]



# import pygame, sys

# pygame.init()
# SCREEN = pygame.display.set_mode((1280, 720))

# class PlayerJump(pygame.sprite.Sprite):
# 	def __init__(self, pos_x, pos_y):
# 		super().__init__()
# 		self.mov_animation = False
# 		self.sprites = []
# 		self.sprites.append(pygame.image.load('assets\SpriteJump\Bird1.png'))
# 		self.sprites.append(pygame.image.load('assets\SpriteJump\Bird2.png'))
# 		self.sprites.append(pygame.image.load('assets\SpriteJump\Bird3.png'))
# 		self.current_sprite = 0
# 		self.image = self.sprites[self.current_sprite]

# 		self.rect = self.image.get_rect()
# 		self.rect.topleft = [pos_x,pos_y]

# 	def movement(self):
# 		self.mov_animation = True

# 	def update(self,speed):
# 		if self.mov_animation == True:
# 			self.current_sprite += speed
# 			if int(self.current_sprite) >= len(self.sprites):
# 				self.current_sprite = 0
# 				self.mov_animation = False

# 		self.image = self.sprites[int(self.current_sprite)]

# General setup
# pygame.init()
# clock = pygame.time.Clock()

# Game Screen
# screen_width = 400
# screen_height = 400
# screen = pygame.display.set_mode((screen_width,screen_height))
# pygame.display.set_caption("Sprite Animation")

# # Creating the sprites and groups
# moving_sprites = pygame.sprite.Group()
# player = PlayerJump(100,100)
# moving_sprites.add(player)

# while True:
# 	for event in pygame.event.get():
# 		if event.type == pygame.QUIT:
# 			pygame.quit()
# 			sys.exit()
# 		if event.type == pygame.KEYDOWN:
# 			player.movement()

# 	# Drawing
# 	screen.fill((0,0,0))
# 	moving_sprites.draw(screen)
# 	moving_sprites.update(0.25)
# 	pygame.display.flip()
# 	clock.tick(60)