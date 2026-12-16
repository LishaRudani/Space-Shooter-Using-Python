
import pygame
import random

pygame.init()

# Screen
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Shooter Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 30)

# Player
player = pygame.Rect(370, 520, 60, 40)
player_speed = 6

# Bullets and enemies
bullets = []
enemies = []

score = 0
game_over = False

# Create enemies
def create_enemy():
    x = random.randint(0, WIDTH - 40)
    return pygame.Rect(x, 0, 40, 40)

for i in range(5):
    enemies.append(create_enemy())

running = True

while running:

    screen.fill((0, 0, 30))

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_over:
                bullets.append(
                    pygame.Rect(player.centerx - 5,
                                player.top, 10, 20)
                )

            if event.key == pygame.K_r and game_over:
                score = 0
                bullets.clear()
                enemies.clear()

                for i in range(5):
                    enemies.append(create_enemy())

                player.x = 370
                game_over = False

    keys = pygame.key.get_pressed()

    if not game_over:

        # Player movement
        if keys[pygame.K_LEFT] and player.left > 0:
            player.x -= player_speed

        if keys[pygame.K_RIGHT] and player.right < WIDTH:
            player.x += player_speed

        # Move bullets
        for bullet in bullets[:]:
            bullet.y -= 8

            if bullet.bottom < 0:
                bullets.remove(bullet)

        # Move enemies
        for enemy in enemies[:]:
            enemy.y += 3

            if enemy.top > HEIGHT:
                enemies.remove(enemy)
                enemies.append(create_enemy())

            # Player collision
            if player.colliderect(enemy):
                game_over = True

            # Bullet collision
            for bullet in bullets[:]:
                if enemy.colliderect(bullet):
                    enemies.remove(enemy)
                    bullets.remove(bullet)
                    enemies.append(create_enemy())
                    score += 10
                    break

    # Draw player
    pygame.draw.rect(screen, (0, 200, 255), player)

    # Draw bullets
    for bullet in bullets:
        pygame.draw.rect(screen, (255, 255, 0), bullet)

    # Draw enemies
    for enemy in enemies:
        pygame.draw.rect(screen, (255, 50, 50), enemy)

    # Score
    score_text = font.render(
        f"Score: {score}", True, (255, 255, 255)
    )
    screen.blit(score_text, (10, 10))

    # Game over
    if game_over:
        text = font.render(
            "GAME OVER - Press R to Restart",
            True, (255, 0, 0)
        )
        screen.blit(text, (180, 280))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
