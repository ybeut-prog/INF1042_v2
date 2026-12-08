
import pygame
import os

# Screen settings
WIDTH = 900
HEIGHT = 550
FPS = 60

# Colors
BG = (30, 30, 45)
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
GRAVITY = 5
LOW_GRAVITY = 1.5
PLAYER_SPEED = 5
JUMP_POWER = -15

# Sprite settings
SPRITE_WIDTH = 90
SPRITE_HEIGHT = 110

# Fireball settings
FIREBALL_SPEED = 9
FIREBALL_DAMAGE = 20
FIREBALL_SIZE = 28

# Special ability settings
SPECIAL_DURATION = 180
SPECIAL_COOLDOWN = 300

# Asset folder
ASSET_DIR = os.path.join(os.path.dirname(__file__), "assets")


def create_fonts():
    font = pygame.font.SysFont(None, 45)
    small_font = pygame.font.SysFont(None, 28)
    return font, small_font
