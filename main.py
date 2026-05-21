import pygame
import sys
import random

pygame.init()

WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dodge Game - FUNGERAR!")
clock = pygame.time.Clock()

# Färger
RED = (255, 0, 0)
BLUE = (0, 0, 255)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
player_x = 400
player_y = 500
player_width = 50
player_height = 50
player_speed = 5


# Fallande objekt
falling_x = random.randint(0, WIDTH - 30)
falling_y = 0
falling_width = 30
falling_height = 30
falling_speed = 3


# Game state
score = 0
lives = 3
game_over = False
font = pygame.font.Font(None, 36)


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
   
    if not game_over:
        # Rörelse
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player_x -= player_speed
        if keys[pygame.K_RIGHT]:
            player_x += player_speed
       
        # Håll på skärmen
        if player_x < 0:
            player_x = 0
        if player_x > WIDTH - player_width:
            player_x = WIDTH - player_width
       
        # Uppdatera fallande objekt
        falling_y += falling_speed
       
