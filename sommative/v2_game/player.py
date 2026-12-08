
import pygame
import math
from settings import *


class Player:

    def __init__(self, x, color, controls, facing):

        self.rect = pygame.Rect(x, GROUND - 90, 50, 90)

        self.color = color
        self.controls = controls
        self.health = 100
        self.speed = PLAYER_SPEED

        self.velocity_y = 0
        self.on_ground = True
        self.facing = facing

        # Animation
        self.walk_frame = 0

        # Attacks
        self.attack_timer = 0
        self.attack_type = ""
        self.cooldown = 0

        # Blocking
        self.blocking = False

        # Hit effect
        self.hit_flash = 0

        # Low gravity special
        self.low_gravity_timer = 0
        self.special_cooldown = 0

        # Fireball cooldown
        self.fireball_cooldown = 0

    def attack(self, kind):

        if self.cooldown == 0 and not self.blocking:
            self.attack_type = kind
            self.attack_timer = 12
            self.cooldown = 25

    def gravity_special(self):

        if self.special_cooldown == 0:
            self.low_gravity_timer = SPECIAL_DURATION
            self.special_cooldown = SPECIAL_COOLDOWN

    def shoot_fireball(self):

        if self.fireball_cooldown == 0 and not self.blocking:

            self.fireball_cooldown = 60

            return Fireball(
                self.rect.centerx,
                self.rect.centery,
                self.facing,
                self
            )

        return None

    def update(self, keys):

        dx = 0

        self.blocking = keys[self.controls["block"]]

        # Cooldowns
        if self.cooldown > 0:
            self.cooldown -= 1

        if self.fireball_cooldown > 0:
            self.fireball_cooldown -= 1

        if self.special_cooldown > 0:
            self.special_cooldown -= 1

        if self.low_gravity_timer > 0:
            self.low_gravity_timer -= 1

        if self.attack_timer > 0:
            self.attack_timer -= 1

        if self.hit_flash > 0:
            self.hit_flash -= 1

        # Movement
        if keys[self.controls["left"]]:
            dx -= self.speed

        if keys[self.controls["right"]]:
            dx += self.speed

        # Cannot walk while attacking or blocking
        if self.attack_timer > 0 or self.blocking:
            dx = 0

        if dx != 0:
            self.walk_frame += 0.25

        self.rect.x += dx

        self.rect.left = max(0, self.rect.left)
        self.rect.right = min(WIDTH, self.rect.right)

        # Gravity
        gravity = LOW_GRAVITY if self.low_gravity_timer > 0 else GRAVITY

        self.velocity_y += gravity
        self.rect.y += self.velocity_y

        # Ground collision
        if self.rect.bottom >= GROUND:
            self.rect.bottom = GROUND
            self.velocity_y = 0
            self.on_ground = True
        else:
            self.on_ground = False

        # Jump
        if keys[self.controls["jump"]] and self.on_ground:
            self.velocity_y = JUMP_POWER
            self.on_ground = False

    # Draw player using Pygame shapes
    def draw(self, screen):

        x = self.rect.centerx
        bottom = self.rect.bottom

        # Colours
        body_color = self.color
        skin_color = (255, 205, 160)
        leg_color = (35, 35, 45)

        if self.hit_flash > 0:
            body_color = WHITE
            skin_color = WHITE
            leg_color = WHITE

        direction = self.facing

        # Walking animation
        swing = math.sin(self.walk_frame) * 15

        # Body positions
        head_y = bottom - 76
        shoulder_y = bottom - 57
        hip_y = bottom - 28

        # Low gravity effect
        if self.low_gravity_timer > 0:
            pygame.draw.circle(
                screen, CYAN,
                (x, bottom - 40), 48, 3
            )

        # Head
        pygame.draw.circle(
            screen, skin_color,
            (x, head_y), 15
        )

        # Eyes
        eye_x = x + direction * 6
        pygame.draw.circle(
            screen, (20, 20, 20),
            (eye_x, head_y - 2), 2
        )

        # Body
        pygame.draw.rect(
            screen, body_color,
            (x - 14, bottom - 61, 28, 36),
            border_radius=5
        )

        # Arms
        if self.attack_timer > 0 and self.attack_type == "punch":

            # Punching arm
            pygame.draw.line(
                screen, body_color,
                (x, shoulder_y),
                (x + direction * 43, shoulder_y - 5),
                11
            )

            pygame.draw.circle(
                screen, skin_color,
                (x + direction * 43, shoulder_y - 5), 7
            )

            # Other arm
            pygame.draw.line(
                screen, body_color,
                (x, shoulder_y),
                (x - direction * 20, shoulder_y + 15),
                9
            )

        elif self.blocking:

            # Arms raised to block
            pygame.draw.line(
                screen, body_color,
                (x - 8, shoulder_y),
                (x + direction * 18, shoulder_y - 22),
                10
            )

            pygame.draw.line(
                screen, body_color,
                (x + 8, shoulder_y),
                (x + direction * 25, shoulder_y - 8),
                10
            )

            pygame.draw.circle(
                screen, YELLOW,
                (x + direction * 22, shoulder_y - 15), 5
            )

        else:

            # Walking arms
            pygame.draw.line(
                screen, body_color,
                (x - 10, shoulder_y),
                (x - 22 + swing, bottom - 35),
                9
            )

            pygame.draw.line(
                screen, body_color,
                (x + 10, shoulder_y),
                (x + 22 - swing, bottom - 35),
                9
            )

        # Legs
        if self.attack_timer > 0 and self.attack_type == "kick":

            # Kicking leg
            pygame.draw.line(
                screen, leg_color,
                (x + direction * 5, hip_y),
                (x + direction * 48, hip_y + 5),
                12
            )

            # Other leg
            pygame.draw.line(
                screen, leg_color,
                (x - 5, hip_y),
                (x - 10, bottom),
                11
            )

        else:

            # Walking legs
            pygame.draw.line(
                screen, leg_color,
                (x - 7, hip_y),
                (x - 12 + swing, bottom),
                11
            )

            pygame.draw.line(
                screen, leg_color,
                (x + 7, hip_y),
                (x + 12 - swing, bottom),
                11
            )

        # Feet
        pygame.draw.circle(
            screen, leg_color,
            (x - 12 + int(swing), bottom), 6
        )

        pygame.draw.circle(
            screen, leg_color,
            (x + 12 - int(swing), bottom), 6
        )


# Fireball class
class Fireball:

    def __init__(self, x, y, direction, owner):

        self.direction = direction
        self.owner = owner

        self.rect = pygame.Rect(
            x - FIREBALL_SIZE // 2,
            y - FIREBALL_SIZE // 2,
            FIREBALL_SIZE,
            FIREBALL_SIZE
        )

    def update(self):
        self.rect.x += FIREBALL_SPEED * self.direction

    def draw(self, screen):

        # Outer fireball
        pygame.draw.circle(
            screen, RED,
            self.rect.center, 15
        )

        # Middle fire
        pygame.draw.circle(
            screen, ORANGE,
            self.rect.center, 11
        )

        # Inner fire
        pygame.draw.circle(
            screen, YELLOW,
            self.rect.center, 6
        )
