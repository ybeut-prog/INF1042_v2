
import pygame
import sys

pygame.init()

from settings import *
from player import Player


screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ultimate Fighters")
clock = pygame.time.Clock()

# Players
p1 = Player(
    200, BLUE,
    {
        "left": pygame.K_a,
        "right": pygame.K_d,
        "jump": pygame.K_w,
        "block": pygame.K_s
    }, 1
)

p2 = Player(
    650, RED,
    {
        "left": pygame.K_LEFT,
        "right": pygame.K_RIGHT,
        "jump": pygame.K_UP,
        "block": pygame.K_DOWN
    }, -1
)

# Game state
game_over = False
winner = ""


def health_bar(x, y, health, color):
    pygame.draw.rect(screen, GRAY, (x, y, 300, 25))

    pygame.draw.rect(
        screen, color,
        (x, y, max(0, 300 * health / 100), 25)
    )


def check_attack(attacker, defender):

    if attacker.attack_timer == 8:

        reach = 65 if attacker.attack_type == "punch" else 85

        if attacker.facing == 1:
            hitbox = pygame.Rect(
                attacker.rect.right,
                attacker.rect.y + 15,
                reach, 65
            )
        else:
            hitbox = pygame.Rect(
                attacker.rect.left - reach,
                attacker.rect.y + 15,
                reach, 65
            )

        if hitbox.colliderect(defender.rect):

            damage = 10 if attacker.attack_type == "punch" else 15

            if defender.blocking:
                damage = 2

            defender.health = max(0, defender.health - damage)
            defender.hit_flash = 8

            # Knockback
            direction = attacker.facing
            defender.rect.x += direction * 25

            defender.rect.left = max(0, defender.rect.left)
            defender.rect.right = min(WIDTH, defender.rect.right)


def reset_game():
    global game_over, winner

    p1.health = 100
    p2.health = 100

    p1.rect.topleft = (200, GROUND - 90)
    p2.rect.topleft = (650, GROUND - 90)

    for player in [p1, p2]:
        player.velocity_y = 0
        player.on_ground = True
        player.attack_timer = 0
        player.attack_type = ""
        player.cooldown = 0
        player.hit_flash = 0
        player.blocking = False

    game_over = False
    winner = ""


# Main game loop
running = True

while running:

    clock.tick(FPS)
    screen.fill(BG)

    # Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN and not game_over:

            if event.key == pygame.K_f:
                p1.attack("punch")

            if event.key == pygame.K_g:
                p1.attack("kick")

            if event.key == pygame.K_k:
                p2.attack("punch")

            if event.key == pygame.K_l:
                p2.attack("kick")

        if event.type == pygame.KEYDOWN and game_over:

            if event.key == pygame.K_r:
                reset_game()

    # Update game
    if not game_over:

        keys = pygame.key.get_pressed()

        p1.update(keys)
        p2.update(keys)

        p1.facing = 1 if p1.rect.centerx < p2.rect.centerx else -1
        p2.facing = -p1.facing

        check_attack(p1, p2)
        check_attack(p2, p1)

        if p1.health <= 0:
            winner = "PLAYER 2 WINS!"
            game_over = True

        if p2.health <= 0:
            winner = "PLAYER 1 WINS!"
            game_over = True

    # Arena
    pygame.draw.rect(
        screen, GREEN,
        (0, GROUND, WIDTH, HEIGHT - GROUND)
    )

    # Health bars
    health_bar(40, 30, p1.health, BLUE)
    health_bar(560, 30, p2.health, RED)

    screen.blit(FONT.render("PLAYER 1", True, WHITE), (40, 5))
    screen.blit(FONT.render("PLAYER 2", True, WHITE), (750, 5))

    # Draw players
    p1.draw(screen)
    p2.draw(screen)

    # Game over
    if game_over:

        text = FONT.render(winner, True, YELLOW)

        screen.blit(
            text,
            (WIDTH // 2 - text.get_width() // 2, 200)
        )

        restart = SMALL_FONT.render(
            "Press R to restart", True, WHITE
        )

        screen.blit(restart, (370, 260))

    pygame.display.flip()

pygame.quit()
sys.exit()
