import pygame
import sys
import random


pygame.init()


WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dodging Game")
clock = pygame.time.Clock()


# Färger
RED = (255, 0, 0)
BLUE = (0, 0, 255)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)


# Spelare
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
       
        # Återställ om det når botten
        if falling_y > HEIGHT:
            falling_y = 0
            falling_x = random.randint(0, WIDTH - falling_width)
            score += 1
            falling_speed += 0.2
       
        # Kollision
        player_rect = pygame.Rect(player_x, player_y, player_width, player_height)
        falling_rect = pygame.Rect(falling_x, falling_y, falling_width, falling_height)
       
        if player_rect.colliderect(falling_rect):
            lives -= 1
            falling_y = 0
            falling_x = random.randint(0, WIDTH - falling_width)
           
            if lives <= 0:
                game_over = True
   
    # Rita allt
    screen.fill(BLACK)
    pygame.draw.rect(screen, BLUE, (player_x, player_y, player_width, player_height))
    pygame.draw.rect(screen, RED, (falling_x, falling_y, falling_width, falling_height))
   
    # Visa poäng och liv
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))
 lives_text = font.render(f"Lives: {lives}", True, WHITE)
    screen.blit(lives_text, (10, 50))
   
    if game_over:
        game_over_text = font.render(f"GAME OVER! Score: {score} - Press R to restart", True, RED)
        screen.blit(game_over_text, (WIDTH//2 - 200, HEIGHT//2))
       
        keys = pygame.key.get_pressed()
        if keys[pygame.K_r]:
            # Återställ spelet
            game_over = False
            score = 0
            lives = 3
            falling_speed = 3
            falling_y = 0
            player_x = 400
   
    pygame.display.flip()
    clock.tick(60)



