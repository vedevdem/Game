import pygame
from pygame.sprite import Sprite

class Bullet(Sprite):
	def __init__(self, ai_game):
		# создание объекта снарядов в текущей позиции коробля
		super().__init__()
		self.image = pygame.image.load("ship.bmp")
		
		self.screen = ai_game.screen
		self.settings = ai_game.settings
		self.color = self.settings.bullet_color

		# создание снаряда в позиции (0,0) и назначение правильной позиции
		self.rect = pygame.Rect(0, 0, self.settings.bullet_width, self.settings.bullet_height)
		self.rect.midtop = ai_game.ship.rect.midtop

		# позиция снаряда хранится в вещественном формате
		self.y = float(self.rect.y)

	def update(self):
		# перемещение снарядов по экрану
		self.y -= self.settings.bullet_speed_factor
		# обновление позиции прямоугольника 
		self.rect.y = self.y

	def draw_bullet(self):
		# вывод снаряда на экран
		#self.screen.blit(self.image, self.rect)
		pygame.draw.rect(self.screen, self.color, self.rect)