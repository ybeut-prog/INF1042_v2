
import pygame
from settings import *


class Player:

    def __init__(self, x, color, controls, facing, sprite):

        self.rect = pygame.Rect(x, GROUND - 90, 50, 90)

        self.color = color
        self.controls = controls
        self.health = 100
        self.speed = PLAYER_SPEED

        self.velocity_y = 0
        self.on_ground = True
        self.facing = facing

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

        # Load sprite
        image_path = os.path.join(ASSET_DIR, sprite)

        self.image = pygame.image.load(image_path).convert_alpha()

        self.image = pygame.transform.scale(
            self.image,
            (SPRITE_WIDTH, SPRITE_HEIGHT)
        )

    # Punch and kick
    def attack(self, kind):

        if self.cooldown == 0 and not self.blocking:

            self.attack_type = kind
            self.attack_timer = 12
            self.cooldown = 25

    # Low gravity special
    def gravity_special(self):

        if self.special_cooldown == 0:

            self.low_gravity_timer = SPECIAL_DURATION
            self.special_cooldown = SPECIAL_COOLDOWN

    # Create fireball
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

    # Update player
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

        if dx:
            self.facing = 1 if dx > 0 else -1

        # Cannot walk while attacking or blocking
        if self.attack_timer > 0 or self.blocking:
            dx = 0

        self.rect.x += dx

        self.rect.left = max(0, self.rect.left)
        self.rect.right = min(WIDTH, self.rect.right)

        # Gravity
        if self.low_gravity_timer > 0:
            gravity = LOW_GRAVITY
        else:
            gravity = GRAVITY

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

    # Draw player
    def draw(self, screen):

        image = self.image

        # Flip sprite
        if self.facing == -1:
            image = pygame.transform.flip(
                self.image, True, False
            )

        # Flash when hit
        if self.hit_flash > 0:

            image = image.copy()

            image.fill(
                WHITE,
                special_flags=pygame.BLEND_RGB_ADD
            )

        screen.blit(
            image,
            (
                self.rect.centerx - SPRITE_WIDTH // 2,
                self.rect.bottom - SPRITE_HEIGHT
            )
        )

        # Attack indicator
        if self.attack_timer > 0:

            reach = 65 if self.attack_type == "punch" else 85

            height = 15 if self.attack_type == "punch" else 25

            if self.facing == 1:

                attack_rect = pygame.Rect(
                    self.rect.right,
                    self.rect.y + 30,
                    reach,
                    height
                )

            else:

                attack_rect = pygame.Rect(
                    self.rect.left - reach,
                    self.rect.y + 30,
                    reach,
                    height
                )

            pygame.draw.rect(screen, YELLOW, attack_rect)

        # Blocking indicator
        if self.blocking:

            pygame.draw.circle(
                screen,
                YELLOW,
                self.rect.center,
                35,
                3
            )

        # Low gravity indicator
        if self.low_gravity_timer > 0:

            pygame.draw.circle(
                screen,
                CYAN,
                self.rect.center,
                48,
                2
            )


# Fireball class
class Fireball:

    def __init__(self, x, y, direction, owner):

        self.direction = direction
        self.owner = owner

        if direction == 1:
            x = x
        else:
            x -= FIREBALL_SIZE

        self.rect = pygame.Rect(
            x,
            y - FIREBALL_SIZE // 2,
            FIREBALL_SIZE,
            FIREBALL_SIZE
        )

    # Move fireball
    def update(self):

        self.rect.x += FIREBALL_SPEED * self.direction

    # Draw fireball
    def draw(self, screen):

        pygame.draw.circle(
            screen,
            RED,
            self.rect.center,
            15
        )

        pygame.draw.circle(
            screen,
            ORANGE,
            self.rect.center,
            11
        )

        pygame.draw.circle(
            screen,
            YELLOW,
            self.rect.center,
            6
        )
