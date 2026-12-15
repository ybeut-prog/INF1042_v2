
import pygame
winner_1= 0
winner_2= 0
# Screen settings
WIDTH = 1800
HEIGHT = 900
FPS = 60

# Colors
#BG = (30, 30, 45)
BG = (255, 255, 200)
WHITE = (255, 255, 255)
RED = (230, 50, 50)
BLUE = (50, 120, 255)
GREEN = (40, 220, 80)
YELLOW = (255, 220, 50)
GRAY = (90, 90, 100)
CYAN = (50, 220, 255)
ORANGE = (255, 130, 20)

# Game settings
GROUND = 460
GRAVITY = 0.8
LOW_GRAVITY = 0.4
PLAYER_SPEED = 5
JUMP_POWER = -15

# Fireball settings
FIREBALL_SPEED = 9
FIREBALL_DAMAGE = 20
FIREBALL_SIZE = 28

# Special ability settings
SPECIAL_DURATION = 180
SPECIAL_COOLDOWN = 300

# Burrower settings
BURROW_DURATION = 20
BURROW_COOLDOWN = 40

# Lunge settings
LUNGE_DISTANCE = 30
LUNGE_DURATION = 10
LUNGE_COOLDOWN = 120

def create_fonts():
    font = pygame.font.SysFont(None, 45)
    small_font = pygame.font.SysFont(None, 45)
    return font, small_font
arm_length = 65