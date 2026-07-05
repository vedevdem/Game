import pygame
from pygame.sprite import Sprite

class Ship(Sprite):
	def __init__(self, ai_game):
		super().__init__()
		# инициализация корабля и начальной позиции
		self.screen = ai_game.screen
		self.settings = ai_game.settings
		self.screen_rect = ai_game.screen.get_rect()

		# загрузка корабля и получает прямоугольник
		self.image = pygame.image.load('ship.bmp')
		self.rect = self.image.get_rect()

		# каждый новый корабль у нижнего края экрана 
		self.rect.midbottom = self.screen_rect.midbottom

		# каждый новый корабль будет создавать по середине
		#self.rect.center = self.screen_rect.center ##

		# сохранение вещественных координаты центра коробля
		self.x = float(self.rect.x)
		self.y = float(self.rect.y) ##

		# флаги и перемещения
		self.moving_right = False
		self.moving_left = False
		self.moving_up = False ##
		self.moving_down = False ##


	def update(self):
		if self.moving_right and self.rect.right < self.screen_rect.right:
			self.x += self.settings.ship_speed_factor
		if self.moving_left and self.rect.left > 0:
			self.x -= self.settings.ship_speed_factor

		if self.moving_up: ##
			self.rect.y -= 1 ##
		if self.moving_down: ##
			self.rect.y += 1 ##

		# обновление атрибута 
		self.rect.x = self.x

	def blitme(self):
		# Рисует корабль в текущей позиции
		self.screen.blit(self.image, self.rect)

	def center_ship(self):
		#self.rect.center = self.screen_rect.center
		self.rect.midbottom = self.screen_rect.midbottom
		self.x = float(self.rect.x)
		