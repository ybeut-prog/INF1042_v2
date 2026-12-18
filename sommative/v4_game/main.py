#add freeze frame abilites to (parry) and (menu) and add score and make boss progression
import sys
import pygame
from settings import *
from player import Player, Fireball, Boss
#372, is where menu draw will be

pygame.init()
print("To move: \nPlayer One: WASD, \nPlayer Two: Arrow Keys "
      "\nOne's kicks: G\nOne's punches: F "
      "\nTwo's kicks: L\nTwo's punches: K ")




# -------------------- MENUS --------------------
def choose_game_mode():
    while True:
        print("\nULTIMATE FIGHTERS")
        print("1. Normal mode (two players)")
        print("2. Boss mode (one player vs computer boss)")
        choice = input("Choose mode: ").strip()
        if choice == "1":
            return "normal"
        if choice == "2":
            return "boss"


        print("Please enter 1 or 2.")


def choose_character(player_number):
    while True:
        print(f"\nPLAYER {player_number}: Choose your fighter")
        print("1. Standard Fighter")
        print("2. Burrower")
        print("3. Scrapper")
        choice = input("Your choice: ").strip()
        if choice == "1":
            if player_number == 1:
                print("Q to fireball, E to reduce gravity")
            else:
                print("O to fireball, I to reduce gravity")
            return "standard"
        if choice == "2":
            if player_number == 1:
                print("Z to burrow, X to lunge")
            else:
                print("N to burrow, M to lunge")
            return "burrower"
        if choice == "3":
            if player_number == 1:
                print("Parry is C")
            else:
                print("Parry is Commakey")
            return"scrapper"
        print("Invalid choice. Enter 1 or 2 or 3.")


mode = choose_game_mode()
p1_type = choose_character(1)
p2_type = choose_character(2) if mode == "normal" else None


# -------------------- PAUSE SCREEN --------------------






# -------------------- CREATE FIGHTERS --------------------

FONT, SMALL_FONT = create_fonts()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ultimate Fighters")
clock = pygame.time.Clock()



p1_controls = {
    "left": pygame.K_a,
    "right": pygame.K_d,
    "jump": pygame.K_w,
    "block": pygame.K_s,
    "burrow": pygame.K_z,
    "lunge": pygame.K_x,
    "parry": pygame.K_c
}
p2_controls = {
    "left": pygame.K_LEFT,
    "right": pygame.K_RIGHT,
    "jump": pygame.K_UP,
    "block": pygame.K_DOWN,
    "burrow": pygame.K_n,
    "lunge": pygame.K_m,
    "parry": pygame.K_COMMA
}

p1 = Player(200, BLUE, p1_controls, 1, p1_type)
if mode == "normal":
    p2 = Player(WIDTH - 190, RED, p2_controls, -1, p2_type)
    boss = None
else:
    p2 = None
    boss = Boss(WIDTH - 300)



fireballs = []
game_over = False
winner = ""
paused = False
return_to_menu = False


def health_bar(x, y, health, color, max_health=100, width=300):
    pygame.draw.rect(screen, GRAY, (x, y, width, 25))
    fill_width = max(0, width * health / max_health)
    pygame.draw.rect(screen, color, (x, y, fill_width, 25))
    pygame.draw.rect(screen, (25, 25, 25), (x, y, width, 25), 2)
hitstop = 0
HITSTOP_DURATION = 8
def apply_hit(attacker, defender, damage, block_damage=2):

    # Successful parry
    if getattr(defender, "parry_timer", 0) > 0:
        global hitstop
        hitstop = HITSTOP_DURATION
        defender.parry_timer = 0

        attacker.health = max(0, attacker.health - defender.parry_damage)
        attacker.hit_flash = 10

        # Push attacker backwards
        attacker.rect.x -= attacker.facing * 35
        attacker.rect.left = max(0, attacker.rect.left)
        attacker.rect.right = min(WIDTH, attacker.rect.right)

        return True

    # Normal block
    if getattr(defender, "blocking", False):
        damage = block_damage

    defender.health = max(0, defender.health - damage)
    defender.hit_flash = 8

    return False

def check_attack(attacker, defender):
    if attacker.attack_timer == 8:
        if getattr(defender, "is_burrowed", False):
            return
        reach = attacker.punch_reach if attacker.attack_type == "punch" else attacker.kick_reach
        damage = attacker.punch_damage if attacker.attack_type == "punch" else attacker.kick_damage

        if attacker.facing == 1:
            hitbox = pygame.Rect(attacker.rect.right, attacker.rect.y + 15, reach, 65)
        else:
            hitbox = pygame.Rect(attacker.rect.left - reach, attacker.rect.y + 15, reach, 65)
        if hitbox.colliderect(defender.rect):

            parried = apply_hit(attacker, defender, damage)

            if parried:
                return


            # Knockback: kicks push farther than punches
            if attacker.attack_type == "kick":
                defender.rect.x += attacker.facing * 70
            else:
                defender.rect.x += attacker.facing * 25

            # Keep defender inside the arena
            defender.rect.left = max(0, defender.rect.left)
            defender.rect.right = min(WIDTH, defender.rect.right)


def update_fireballs():
    for fireball in fireballs[:]:
        fireball.update()

        if fireball.owner is p1:
            defender = p2 if mode == "normal" else boss
        elif mode == "boss" and fireball.owner is boss:
            defender = p1
        else:
            defender = p1

        if defender is not None and fireball.rect.colliderect(defender.rect):
            if not getattr(defender, "is_burrowed", False):
                apply_hit(fireball.owner, defender, FIREBALL_DAMAGE, 5)

            fireballs.remove(fireball)
            continue

        if fireball.rect.right < 0 or fireball.rect.left > WIDTH:
            fireballs.remove(fireball)



def reset_game():
    global game_over, winner
    p1.health = p1.max_health
    p1.rect.topleft = (200, GROUND - 90)
    reset_player_state(p1)


    if mode == "normal":
        p2.health = p2.max_health
        p2.rect.topleft = (WIDTH - 190, GROUND - 90)
        reset_player_state(p2)
    else:
        boss.reset()

    fireballs = []

    # Score
    Player_1_Wins = 0
    Player_2_Wins = 0
    Boss_Wins = 0
    Round = 1

    # Boss progression colours
    Boss_Colors = [
        DARK_PURPLE,
        PURPLE,
        BLUE,
        RED,
        ORANGE
    ]

    game_over = False
    winner = ""
    paused = False
    return_to_menu = False

def reset_player_state(player):
    player.parry_timer = 0
    player.parry_cooldown = 0
    player.is_burrowed = False
    player.burrow_timer = 0
    player.burrow_cooldown = 0
    player.lunge_timer = 0
    player.lunge_cooldown = 0
    player.lunge_has_hit = False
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



# -------------------- MAIN GAME LOOP --------------------
running = True
while running:
    clock.tick(FPS)
    screen.fill(BG)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:

            if paused:
                if event.key == pygame.K_y:
                    pygame.quit()
                    sys.exit()

                elif event.key == pygame.K_m:
                    return_to_menu = True
                    running = False

                elif event.key == pygame.K_ESCAPE:
                    paused = False

            elif not game_over:
                if event.key == pygame.K_ESCAPE:
                    paused = True
        if event.type == pygame.KEYDOWN and not game_over and not paused:
            if event.key == p1_controls["parry"]:
                p1.parry()


            if mode == "normal":
                if event.key == p2_controls["parry"]:
                    p2.parry()

            # Player 1 attacks and abilities
            if event.key == pygame.K_f:
                p1.attack("punch")
            elif event.key == pygame.K_g:
                p1.attack("kick")
            elif event.key == pygame.K_q:
                projectile = p1.shoot_fireball()
                if projectile:
                    fireballs.append(projectile)
            elif event.key == pygame.K_e:
                p1.gravity_special()
            elif event.key == pygame.K_z:
                p1.burrow()
            elif event.key == pygame.K_x:
                p1.lunge()

            # Player 2 controls exist only in normal mode.
            if mode == "normal":
                if event.key == pygame.K_k:
                    p2.attack("punch")
                elif event.key == pygame.K_l:
                    p2.attack("kick")
                elif event.key == pygame.K_o:
                    projectile = p2.shoot_fireball()
                    if projectile:
                        fireballs.append(projectile)
                elif event.key == pygame.K_i:
                    p2.gravity_special()
                elif event.key == pygame.K_n:
                    p2.burrow()
                elif event.key == pygame.K_m:
                    p2.lunge()

        if event.type == pygame.KEYDOWN and game_over and event.key == pygame.K_r:
            reset_game()
            Round += 1
        if event.type == pygame.KEYDOWN and game_over and event.key == pygame.K_y:
            pygame.quit()
            sys.exit()

    # GAME UPDATES
    if not game_over and not paused:

        if hitstop > 0:
            hitstop -= 1

        else:
            keys = pygame.key.get_pressed()

            p1.update(keys)

            if mode == "normal":
                p2.update(keys)

                p1.facing = 1 if p1.rect.centerx < p2.rect.centerx else -1
                p2.facing = -p1.facing

                # CHECK PUNCHES AND KICKS
                check_attack(p1, p2)
                check_attack(p2, p1)

            else:
                boss.update(p1, fireballs)

                p1.facing = 1 if p1.rect.centerx < boss.rect.centerx else -1

                # CHECK PLAYER ATTACKS AGAINST BOSS
                check_attack(p1, boss)

        if mode == "normal":
            p1.facing = 1 if p1.rect.centerx < p2.rect.centerx else -1
            p2.facing = -p1.facing
            check_attack(p1, p2)
            check_attack(p2, p1)

            # Player 1 lunge attack
            if p1.lunge_timer > 0 and not p1.lunge_has_hit:
                if abs(p1.rect.centerx - p2.rect.centerx) < p1.lunge_range + 25:
                    apply_hit(p1, p2, p1.lunge_damage, 5)

                    p2.rect.x += p1.facing * 70
                    p1.lunge_has_hit = True

            # Player 2 lunge attack
            if p2.lunge_timer > 0 and not p2.lunge_has_hit:
                if abs(p2.rect.centerx - p1.rect.centerx) < p2.lunge_range + 25:
                    apply_hit(p2, p1, p2.lunge_damage, 5)

                    p1.rect.x += p2.facing * 70
                    p2.lunge_has_hit = True

            if p1.health <= 0:
                winner = "PLAYER 2 WINS!"
                game_over = True
            elif p2.health <= 0:
                winner = "PLAYER 1 WINS!"
                game_over = True
        else:
            boss.update(p1, fireballs)
            p1.facing = 1 if p1.rect.centerx < boss.rect.centerx else -1
            check_attack(p1, boss)
            if p1.lunge_timer > 0 and not p1.lunge_has_hit:
                if abs(p1.rect.centerx - boss.rect.centerx) < p1.lunge_range + 45:
                    boss.health = max(0, boss.health - p1.lunge_damage)
                    boss.hit_flash = 10
                    boss.rect.x += p1.facing * 70
                    p1.lunge_has_hit = True

            if p1.health <= 0:
                winner = "THE BOSS WINS!"
                game_over = True
            elif boss.health <= 0:
                winner = "PLAYER 1 DEFEATED THE BOSS!"
                game_over = True

        update_fireballs()

        # Check health again after projectile hits.
        if mode == "normal":
            if p1.health <= 0:
                Player_1_Wins += 1
                winner = f"PLAYER 2 WINS!P2:{Player_2_Wins}, P1{Player_1_Wins}"
                game_over = True
            elif p2.health <= 0:
                Player_2_Wins += 1
                winner = f"PLAYER 1 WINS! P1: {Player_2_Wins}, P2: {Player_1_Wins}"
                game_over = True
        else:
            if p1.health <= 0:
                Boss_Wins += 1
                winner = f"THE BOSS WINS! BOSS: {Boss_Wins} PLAYER: {Player_1_Wins}"
                game_over = True
            elif boss.health <= 0:
                Player_1_Wins += 1
                winner = f"PLAYER 1 DEFEATED THE BOSS! BOSS: {Boss_Wins} PLAYER: {Player_1_Wins}"
                game_over = True

    # Arena and floor
    pygame.draw.rect(screen, GREEN, (0, GROUND, WIDTH, HEIGHT - GROUND))


    # Health bars and labels
    health_bar(40, 30, p1.health, BLUE, p1.max_health)
    screen.blit(SMALL_FONT.render("PLAYER 1", True, ORANGE), (40, 5))
    screen.blit(SMALL_FONT.render(f"WINS : {Player_1_Wins}", True, BLUE_POINTS), (160, 5))

    if mode == "normal":
        health_bar(WIDTH - 340, 30, p2.health, RED, p2.max_health)
        screen.blit(SMALL_FONT.render("PLAYER 2", True, ORANGE), (WIDTH - 180, 5))
        screen.blit(SMALL_FONT.render(f"WINS : {Player_2_Wins}", True, BLUE_POINTS), (WIDTH - 290, 5))
        screen.blit(FONT.render(f"Round:{Round}", True, YELLOW), (WIDTH/2, 60))
        if p1.low_gravity_timer > 0:
            screen.blit(SMALL_FONT.render("LOW GRAVITY!", True, CYAN), (40, 65))
        if p2.low_gravity_timer > 0:
            screen.blit(SMALL_FONT.render("LOW GRAVITY!", True, CYAN), (WIDTH - 250, 65))
        p2.draw(screen)
    else:
        health_bar(WIDTH - 540, 30, boss.health, PURPLE, boss.max_health, 500)
        boss_color = Boss_Colors[min(Player_1_Wins, len(Boss_Colors) - 1)]
        boss.color = boss_color
        boss_label = "BOSS - RAGE MODE" if boss.rage else "BOSS"
        screen.blit(SMALL_FONT.render(f"LOSES : {Boss_Wins}", True, RED), (290, 5))
        screen.blit(SMALL_FONT.render(boss_label, True, boss_color),
                    (WIDTH - 540, 5))
        if p1.low_gravity_timer > 0:
            screen.blit(SMALL_FONT.render("LOW GRAVITY!", True, CYAN), (40, 65))
        boss.draw(screen)

    p1.draw(screen)

    for fireball in fireballs:
        fireball.draw(screen)

    if game_over:
        result = FONT.render(winner, True, YELLOW)
        screen.blit(result, (WIDTH // 2 - result.get_width() // 2, 200))
        restart = SMALL_FONT.render("Press R to restart", True, ORANGE)
        screen.blit(restart, (WIDTH // 2 - restart.get_width() // 2, 260))
        end_it = SMALL_FONT.render("Press Y to QUIT", True, RED)
        screen.blit(end_it, (WIDTH // 2 - restart.get_width() // 2, 300))

    if paused:
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))

        title = FONT.render("PAUSED", True, YELLOW)
        resume = SMALL_FONT.render("ESC - Resume", True, WHITE)
        menu_text = SMALL_FONT.render("M - Return to Character Selection", True, WHITE)
        quit_text = SMALL_FONT.render("Y - Quit Game", True, RED)

        screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 300))
        screen.blit(resume, (WIDTH // 2 - resume.get_width() // 2, 380))
        screen.blit(menu_text, (WIDTH // 2 - menu_text.get_width() // 2, 430))
        screen.blit(quit_text, (WIDTH // 2 - quit_text.get_width() // 2, 490))


    pygame.display.flip()

if return_to_menu:
    pygame.quit()
    import os
    os.execl(sys.executable, sys.executable, *sys.argv)
