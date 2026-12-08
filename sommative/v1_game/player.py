
import pygame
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
        self.attack_timer = 0
        self.attack_type = ""
        self.cooldown = 0
        self.blocking = False
        self.hit_flash = 0

    def attack(self, kind):
        if self.cooldown == 0 and not self.blocking:
            self.attack_type = kind
            self.attack_timer = 12
            self.cooldown = 25

    def update(self, keys):
        dx = 0
        self.blocking = keys[self.controls["block"]]

        if self.cooldown > 0:
            self.cooldown -= 1

        if self.attack_timer > 0:
            self.attack_timer -= 1

        if self.hit_flash > 0:
            self.hit_flash -= 1

        if keys[self.controls["left"]]:
            dx -= self.speed

        if keys[self.controls["right"]]:
            dx += self.speed

        if dx:
            self.facing = 1 if dx > 0 else -1

        if self.blocking:
            dx = 0

        self.rect.x += dx
        self.rect.left = max(0, self.rect.left)
        self.rect.right = min(WIDTH, self.rect.right)

        # Gravity
        self.velocity_y += GRAVITY
        self.rect.y += self.velocity_y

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

    def draw(self, screen):
        color = WHITE if self.hit_flash else self.color

        pygame.draw.rect(screen, color, self.rect, border_radius=8)

        # Head
        pygame.draw.circle(
            screen, color,
            (self.rect.centerx, self.rect.top - 12), 18
        )

        # Attack animation
        if self.attack_timer > 0:
            reach = 65 if self.attack_type == "punch" else 85
            height = 15 if self.attack_type == "punch" else 25

            if self.facing == 1:
                attack_rect = pygame.Rect(
                    self.rect.right, self.rect.y + 30,
                    reach, height
                )
            else:
                attack_rect = pygame.Rect(
                    self.rect.left - reach, self.rect.y + 30,
                    reach, height
                )

            pygame.draw.rect(screen, YELLOW, attack_rect)

        # Blocking
        if self.blocking:
            pygame.draw.circle(
                screen, YELLOW,
                self.rect.center, 35, 3
            )
