import sys
import pygame

# Инициализация Pygame
pygame.init()

# Создаем пустой экран размером 800x600 пикселей
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Отслеживание нажатий клавиш")

# Главный цикл программы
while True:
    for event in pygame.event.get():
        # Проверяем, не закрыл ли пользователь окно
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Если нажата любая клавиша
        if event.type == pygame.KEYDOWN:
            # Выводим код и строковое имя нажатой клавиши
            print(f"Событие KEYDOWN — Код клавиши: {event.key}, Символ: {pygame.key.name(event.key)}")

    # Обновляем экран (в данном случае он остается черным/пустым)
    pygame.display.flip()
