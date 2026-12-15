
import pygame
import sys
pygame.init()

print("To move: \nPlayer One: WASD, \nPlayer Two: Arrow Keys\nBurrower 1: Z to burrow, X to lunge\nBurrower 2: N to burrow, M to lunge"
      "\nStandard 1: Q to fireball, E to reduce gravity \nStandard 2: O to fireball, I to reduce gravity")
def choose_character(player_number):

    while True:
        print(f"\nPLAYER {player_number}: Choose your fighter")
        print("1. Standard Fighter, pick 1")
        print("2. Burrower, pick 2")
        print("3. Single Player, pick 3")

        choice = input("Your choice: ").strip()

        if choice == "1":
            return "standard"

        elif choice == "2":
            return "burrower"

        print("Invalid choice. Enter 1 or 2.")




p1_type = choose_character(1)
p2_type = choose_character(2)


from settings import *
from player import Player, Fireball




# Initialize
FONT, SMALL_FONT = create_fonts()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ultimate Fighters")

clock = pygame.time.Clock()
# LOAD DUMMY PNG
character_img = pygame.image.load("images/Dummy.png").convert_alpha()
character_img = pygame.transform.scale(character_img, (100, 120))


# Player 1
p1 = Player(
    200,
    BLUE,
    {
        "left": pygame.K_a,
        "right": pygame.K_d,
        "jump": pygame.K_w,
        "block": pygame.K_s,
        "burrow": pygame.K_z,
        "lunge": pygame.K_x
    },
    1,
    p1_type
)

# Player 2
p2 = Player(
    WIDTH -190,
    RED,
    {
        "left": pygame.K_LEFT,
        "right": pygame.K_RIGHT,
        "jump": pygame.K_UP,
        "block": pygame.K_DOWN,
        "burrow": pygame.K_n,
        "lunge": pygame.K_m
    },
    -1,
    p2_type
)

# Game variables
fireballs = []

game_over = False
winner = ""


# Health bar
def health_bar(x, y, health, color):

    pygame.draw.rect(
        screen,
        GRAY,
        (x, y, 300, 25)
    )

    pygame.draw.rect(
        screen,
        color,
        (x, y, max(0, 300 * health / 100), 25)
    )



# Normal attack collision
def check_attack(attacker, defender):

    if attacker.attack_timer == 8:

        if defender.is_burrowed:
            return

        reach = (
            attacker.punch_reach
            if attacker.attack_type == "punch"
            else attacker.kick_reach
        )

        damage = (
            attacker.punch_damage
            if attacker.attack_type == "punch"
            else attacker.kick_damage
        )

        if attacker.facing == 1:
            hitbox = pygame.Rect(
                attacker.rect.right,
                attacker.rect.y + 15,
                reach,
                65
            )
        else:
            hitbox = pygame.Rect(
                attacker.rect.left - reach,
                attacker.rect.y + 15,
                reach,
                65
            )

        if hitbox.colliderect(defender.rect):

            if defender.blocking:
                damage = 2

            defender.health = max(0, defender.health - damage)
            defender.hit_flash = 8

            defender.rect.x += attacker.facing * 25
# Fireball collision
def update_fireballs():

    for fireball in fireballs[:]:

        fireball.update()

        # Determine opponent
        if fireball.owner == p1:
            defender = p2
        else:
            defender = p1

        # Hit opponent

        if (fireball.rect.colliderect(defender.rect) and not defender.is_burrowed):
            damage = FIREBALL_DAMAGE

            if defender.blocking:
                damage = 5

            defender.health = max(
                0,
                defender.health - damage
            )

            defender.hit_flash = 8

            # Remove fireball
            fireballs.remove(fireball)
            continue

        # Remove if outside screen
        if (
            fireball.rect.right < 0
            or fireball.rect.left > WIDTH
        ):

            fireballs.remove(fireball)


# Restart game
def reset_game():
    p1.health = 100
    p2.health = 100

    p1.rect.topleft = (200, GROUND - 90)
    p2.rect.topleft = (WIDTH-190, GROUND - 90)


    for player in [p1, p2]:
        player.is_burrowed = False
        player.burrow_timer = 0
        player.burrow_cooldown = 0

        player.lunge_timer = 0
        player.lunge_cooldown = 0

        player.velocity_y = 0
        player.on_ground = True

        player.attack_timer = 0
        player.attack_type = ""
        player.cooldown = 0

        player.hit_flash = 0
        player.blocking = False

        player.low_gravity_timer = 0
        player.special_cooldown = 0

        player.fireball_cooldown = 0

    fireballs.clear()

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

            # Player 1 attacks
            if event.key == pygame.K_f:
                p1.attack("punch")

            if event.key == pygame.K_g:
                p1.attack("kick")

            # Player 1 fireball
            if event.key == pygame.K_q:

                fireball = p1.shoot_fireball()

                if fireball:
                    fireballs.append(fireball)

            # Player 1 gravity special
            if event.key == pygame.K_e:
                p1.gravity_special()

            # Player 2 attacks
            if event.key == pygame.K_k:
                p2.attack("punch")

            if event.key == pygame.K_l:
                p2.attack("kick")

            # Player 2 fireball
            if event.key == pygame.K_o:

                fireball = p2.shoot_fireball()

                if fireball:
                    fireballs.append(fireball)

            # Player 2 gravity special
            if event.key == pygame.K_i:
                p2.gravity_special()

            # Player 1 burrow
            if event.key == pygame.K_z:
                p1.burrow()

            if event.key == pygame.K_x:
                p1.lunge()

            # Player 2 burrow
            if event.key == pygame.K_n:
                p2.burrow()

            if event.key == pygame.K_m:
                p2.lunge()
            # Player 1 Burrower attack


        # Restart
        if event.type == pygame.KEYDOWN and game_over:

            if event.key == pygame.K_r:
                reset_game()
                game_over = False

    # Update game
    if not game_over:

        keys = pygame.key.get_pressed()

        p1.update(keys)
        p2.update(keys)
        # Player 1 lunge damage
        if p1.lunge_timer > 0 and not p1.lunge_has_hit:
            if abs(p1.rect.centerx - p2.rect.centerx) < p1.lunge_range:
                p2.health -= p1.lunge_damage
                p1.lunge_has_hit = True

        # Player 2 lunge damage
        if p2.lunge_timer > 0 and not p2.lunge_has_hit:
            if abs(p2.rect.centerx - p1.rect.centerx) < p2.lunge_range:
                p1.health -= p2.lunge_damage
                p2.lunge_has_hit = True


        # Face opponent
        p1.facing = 1 if p1.rect.centerx < p2.rect.centerx else -1
        p2.facing = -p1.facing

        # Check attacks
        check_attack(p1, p2)
        check_attack(p2, p1)


        # Update projectiles
        update_fireballs()

        # Check winner
        if p1.health <= 0:
            winner_2 =+ 1
            winner = f"PLAYER 2 WINS!, points of player 2:{winner_2}, points of player 1:{winner_1}"
            game_over = True


        if p2.health <= 0:
            winner_1 = + 1
            winner = f"PLAYER 1 WINS!, points of player 2:{winner_2}, points of player 1:{winner_1}"
            game_over = True

    # Arena
    pygame.draw.rect(
        screen,
        GREEN,
        (0, GROUND, WIDTH, HEIGHT - GROUND)
    )

    # Health bars
    health_bar(40, 30, p1.health, BLUE)
    health_bar(WIDTH-340, 30, p2.health, RED)

    screen.blit(
        SMALL_FONT.render("PLAYER 1", True, ORANGE),
        (40, 5)
    )

    screen.blit(
        SMALL_FONT.render("PLAYER 2", True, ORANGE),
        (WIDTH-180, 5)
    )

    # Special ability indicators

    if p1.low_gravity_timer > 0:

        screen.blit(
            SMALL_FONT.render("LOW GRAVITY!", True, CYAN),
            (40, 65)
        )

    if p2.low_gravity_timer > 0:

        screen.blit(
            SMALL_FONT.render("LOW GRAVITY!", True, CYAN),
            (WIDTH-250, 65)
        )

    # Draw fighters
    p1.draw(screen)
    p2.draw(screen)

    # Draw fireballs
    for fireball in fireballs:
        fireball.draw(screen)

    # Game over
    if game_over:

        text = FONT.render(
            winner,
            True,
            YELLOW
        )

        screen.blit(
            text,
            (
                WIDTH // 2 - text.get_width() // 2,
                200
            )
        )

        restart = SMALL_FONT.render(
            "Press R to restart",
            True,
            ORANGE
        )

        screen.blit(restart, (740, 260))

    pygame.display.flip()


pygame.quit()
sys.exit()
