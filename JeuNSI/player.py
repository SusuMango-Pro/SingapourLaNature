import pygame, sys

pygame.init()
SCREEN = pygame.display.set_mode((1280, 720))

class Player(pygame.sprite.Sprite):
	def __init__(self, pos_x, pos_y):
		super().__init__()
		self.mov_animation = False
		self.sprites = []
		self.sprites.append(pygame.image.load('assets\SpriteMovement\SpriteMov1.png'))
		self.sprites.append(pygame.image.load('assets\SpriteMovement\SpriteMov2.png'))
		self.sprites.append(pygame.image.load('assets\SpriteMovement\SpriteMov3.png'))
		self.sprites.append(pygame.image.load('assets\SpriteMovement\SpriteMov4.png'))
		self.sprites.append(pygame.image.load('assets\SpriteMovement\SpriteMov5.png'))
		self.sprites.append(pygame.image.load('assets\SpriteMovement\SpriteMov6.png'))
		self.sprites.append(pygame.image.load('assets\SpriteMovement\SpriteMov7.png'))
		self.sprites.append(pygame.image.load('assets\SpriteMovement\SpriteMov8.png'))
		self.current_sprite = 0
		self.image = self.sprites[self.current_sprite]

		self.rect = self.image.get_rect()
		self.rect.topleft = [pos_x,pos_y]

	def movement(self):
		self.mov_animation = True

	def update(self,speed):
		if self.mov_animation == True:
			self.current_sprite += speed
			if int(self.current_sprite) >= len(self.sprites):
				self.current_sprite = 0
				self.mov_animation = False

		self.image = self.sprites[int(self.current_sprite)]

# # General setup
# pygame.init()
# clock = pygame.time.Clock()

# # Game Screen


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
# 	SCREEN.fill((0,0,0))
# 	moving_sprites.draw(SCREEN)
# 	moving_sprites.update(0.25)
# 	pygame.display.flip()
# 	clock.tick(60)