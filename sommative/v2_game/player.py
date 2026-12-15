
import pygame
import math
from settings import *


class Player:

    def __init__(self, x, color, controls, facing, character_type="standard"):
        self.can_fireball = character_type != "burrower"
        self.can_use_gravity = character_type != "burrower"

        self.rect = pygame.Rect(x, GROUND - 90, 50, 90)
        self.character_type = character_type
        self.color = color
        self.controls = controls
        self.health = 100
        self.speed = PLAYER_SPEED

        # Character type
        self.character_type = character_type

        # Character stats
        if character_type == "burrower":
            self.punch_reach = 110
            self.kick_reach = 65
            self.punch_damage = 10
            self.kick_damage = 8
        else:
            self.punch_reach = 65
            self.kick_reach = 85
            self.punch_damage = 10
            self.kick_damage = 15

        # Burrow ability
        self.is_burrowed = False
        self.burrow_timer = 0
        self.burrow_cooldown = 0


        # Lunge ability
        self.lunge_timer = 0
        self.lunge_cooldown = 0
        self.velocity_y = 3
        self.on_ground = True
        self.facing = facing
        self.lunge_damage = 20
        self.lunge_range = 65
        self.lunge_has_hit = False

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
        if self.can_use_gravity:
            if self.special_cooldown == 0:
                self.low_gravity_timer = SPECIAL_DURATION
                self.special_cooldown = SPECIAL_COOLDOWN

    # Burrow underground
    def burrow(self):

        if (
                self.character_type == "burrower"
                and self.burrow_cooldown == 0
                and self.on_ground
                and not self.blocking
                and self.attack_timer == 0
                and not self.is_burrowed
        ):
            self.is_burrowed = True
            self.burrow_timer = BURROW_DURATION
            self.burrow_cooldown = BURROW_COOLDOWN

            self.rect.bottom = GROUND
            self.is_burrowing = False
            self.is_burrow_attack_timer = 15

    # Lunge forward
    def lunge(self):

        if (
                self.character_type == "burrower"
                and self.lunge_cooldown == 0
                and not self.is_burrowed
                and not self.blocking
                and self.attack_timer == 0
        ):
            self.lunge_timer = LUNGE_DURATION
            self.lunge_cooldown = LUNGE_COOLDOWN
            self.lunge_has_hit = False

    def shoot_fireball(self):
        if self.can_fireball:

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

        if self.burrow_cooldown > 0:
            self.burrow_cooldown -= 1

        if self.lunge_cooldown > 0:
            self.lunge_cooldown -= 1

        # Movement
        if keys[self.controls["left"]]:
            dx -= self.speed

        if keys[self.controls["right"]]:
            dx += self.speed

        # Underground movement
        if self.is_burrowed:

            self.burrow_timer -= 1

            if keys[self.controls["left"]]:

                self.rect.x -= 10

            if keys[self.controls["right"]]:

                self.rect.x += 10

            self.rect.left = max(0, self.rect.left)
            self.rect.right = min(WIDTH, self.rect.right)

            if self.burrow_timer <= 0:
                self.is_burrowed = False
                self.rect.bottom = GROUND
                self.velocity_y = 0

            return

        # Lunge movement
        if self.lunge_timer > 0:
            self.rect.x += self.facing * LUNGE_DISTANCE
            self.lunge_timer -= 1

            self.rect.left = max(0, self.rect.left)
            self.rect.right = min(WIDTH, self.rect.right)

            return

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
        # Draw underground character

        if self.is_burrowed:

            pygame.draw.ellipse(
                screen,
                (110, 75, 45),
                (self.rect.centerx - 30, GROUND - 12, 60, 24)
            )

            pygame.draw.circle(
                screen,
                (145, 100, 55),
                (self.rect.centerx, GROUND - 5),
                7
            )
            '''
        # Draw underground character
        if self.is_burrowed:
            # Brown transparent hitbox
            hitbox_surface = pygame.Surface(
                (self.burrow_attack_range * 2, 50),
                pygame.SRCALPHA
            )

            pygame.draw.rect(
                hitbox_surface,
                (139, 69, 19, 120),
                (0, 0, self.burrow_attack_range * 2, 50)
            )

            screen.blit(
                hitbox_surface,
                (self.rect.centerx - self.burrow_attack_range, GROUND - 25)
            )

            # Underground body
            pygame.draw.ellipse(
                screen,
                (110, 75, 45),
                (self.rect.centerx - 30, GROUND - 12, 60, 24)
            )

            pygame.draw.circle(
                screen,
                (145, 100, 55),
                (self.rect.centerx, GROUND - 5),
                7
            )
            '''
            return

            return


        x = self.rect.centerx
        bottom = self.rect.bottom
        # Brown transparent burrow hitbox
        if self.character_type == "burrower" and self.is_burrowed:
            hitbox_surface = pygame.Surface(
                (self.burrow_attack_range * 2, 50),
                pygame.SRCALPHA
            )

            pygame.draw.rect(
                hitbox_surface,
                (139, 69, 19, 120),
                (0, 0, self.burrow_attack_range * 2, 50)
            )

            screen.blit(
                hitbox_surface,
                (self.rect.centerx - self.burrow_attack_range, GROUND - 25)
            )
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
        if self.character_type == "burrower":
            arm_length = 80
        else:
            arm_length = 65
        if self.attack_timer > 0 and self.attack_type == "punch":

            # Punching arm
            pygame.draw.line(
                screen, body_color,
                (x, shoulder_y),
                (x + direction * arm_length, shoulder_y - 5),
                11
            )

            pygame.draw.circle(
                screen, skin_color,
                (x + direction * arm_length, shoulder_y - 5), 7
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
        if self.attack_timer > 0 and self.attack_type == "kick":

            # Foot follows the kicking leg
            pygame.draw.circle(
                screen, leg_color,
                (x + self.facing * 48, hip_y + 5), 7
            )

            # Other foot stays on the ground
            pygame.draw.circle(
                screen, leg_color,
                (x - 10, bottom), 6
            )

        else:

            # Normal walking feet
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
