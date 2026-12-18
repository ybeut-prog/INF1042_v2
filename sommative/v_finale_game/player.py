
import math
import pygame
from settings import *


class Player:
    def __init__(self, x, color, controls, facing, character_type="standard"):
        self.knockback = 0
        self.rect = pygame.Rect(x, GROUND - 90, 50, 90)
        self.character_type = character_type
        self.color = color
        self.controls = controls
        self.speed = PLAYER_SPEED

        self.health = 100
        self.max_health = 100

        if character_type == "scrapper":
            self.health = 60
            self.max_health = 60
            self.punch_damage = 25
            self.kick_damage = 30
            self.punch_reach = 70
            self.kick_reach = 90

        elif character_type == "burrower":
            self.punch_reach = 110
            self.kick_reach = 65
            self.punch_damage = 10
            self.kick_damage = 8

        else:
            self.punch_reach = 65
            self.kick_reach = 85
            self.punch_damage = 10
            self.kick_damage = 15

        self.can_use_gravity = character_type == "standard"
        self.can_fireball = character_type == "standard"

        self.parry_timer = 0
        self.parry_cooldown = 0
        self.parry_damage = 20

        self.is_burrowed = False
        self.burrow_timer = 0
        self.burrow_cooldown = 0

        self.lunge_timer = 0
        self.lunge_cooldown = 0
        self.lunge_damage = 20
        self.lunge_range = 65
        self.lunge_has_hit = False

        self.velocity_y = 0
        self.on_ground = True
        self.facing = facing

        self.walk_frame = 0
        self.attack_timer = 0
        self.attack_type = ""
        self.cooldown = 0
        self.blocking = False
        self.hit_flash = 0
        self.low_gravity_timer = 0
        self.special_cooldown = 0
        self.fireball_cooldown = 0

    def attack(self, kind):
        if self.cooldown == 0 and not self.blocking and not self.is_burrowed:
            self.attack_type = kind
            self.attack_timer = 12

            if kind == "kick":
                self.cooldown = 45
            else:
                self.cooldown = 25

    def gravity_special(self):
        if self.can_use_gravity and self.special_cooldown == 0:
            self.low_gravity_timer = SPECIAL_DURATION
            self.special_cooldown = SPECIAL_COOLDOWN

    def burrow(self):
        if (self.character_type == "burrower"
                and self.burrow_cooldown == 0
                and self.on_ground
                and not self.blocking
                and self.attack_timer == 0
                and not self.is_burrowed):

            self.is_burrowed = True
            self.burrow_timer = BURROW_DURATION
            self.burrow_cooldown = BURROW_COOLDOWN
            self.rect.bottom = GROUND

    def parry(self):
        if (self.character_type == "scrapper"
                and self.parry_cooldown == 0
                and self.attack_timer == 0
                and not self.blocking):

            self.parry_timer = 12
            self.parry_cooldown = 90

    def lunge(self):
        if (self.character_type == "burrower"
                and self.lunge_cooldown == 0
                and not self.is_burrowed
                and not self.blocking
                and self.attack_timer == 0):

            self.lunge_timer = LUNGE_DURATION
            self.lunge_cooldown = LUNGE_COOLDOWN
            self.lunge_has_hit = False

    def shoot_fireball(self):
        if self.can_fireball and self.fireball_cooldown == 0 and not self.blocking:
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

        if self.knockback != 0:
            self.rect.x += self.knockback
            self.knockback *= 0.8

            if abs(self.knockback) < 0.5:
                self.knockback = 0

        for attr in (
            "cooldown",
            "fireball_cooldown",
            "special_cooldown",
            "low_gravity_timer",
            "attack_timer",
            "hit_flash",
            "burrow_cooldown",
            "lunge_cooldown",
            "parry_timer",
            "parry_cooldown"
        ):
            value = getattr(self, attr, 0)
            if value > 0:
                setattr(self, attr, value - 1)

        if keys[self.controls["left"]]:
            dx -= self.speed

        if keys[self.controls["right"]]:
            dx += self.speed

        if self.is_burrowed:
            self.burrow_timer -= 1

            if keys[self.controls["left"]]:
                self.rect.x -= 30

            if keys[self.controls["right"]]:
                self.rect.x += 30

            self.rect.left = max(0, self.rect.left)
            self.rect.right = min(WIDTH, self.rect.right)

            if self.burrow_timer <= 0:
                self.is_burrowed = False
                self.rect.bottom = GROUND
                self.velocity_y = 0

            return

        if self.lunge_timer > 0:
            self.rect.x += self.facing * LUNGE_DISTANCE
            self.lunge_timer -= 1

            self.rect.left = max(0, self.rect.left)
            self.rect.right = min(WIDTH, self.rect.right)
            return

        if self.attack_timer > 0 or self.blocking:
            dx = 0

        if dx != 0:
            self.walk_frame += 0.25

        self.rect.x += dx
        self.rect.left = max(0, self.rect.left)
        self.rect.right = min(WIDTH, self.rect.right)

        gravity = LOW_GRAVITY if self.low_gravity_timer > 0 else GRAVITY
        self.velocity_y += gravity
        self.rect.y += self.velocity_y

        if self.rect.bottom >= GROUND:
            self.rect.bottom = GROUND
            self.velocity_y = 0
            self.on_ground = True
        else:
            self.on_ground = False

        if keys[self.controls["jump"]] and self.on_ground:
            self.velocity_y = JUMP_POWER
            self.on_ground = False

    def draw(self, screen):
        if self.is_burrowed:
            pygame.draw.ellipse(
                screen, (110, 75, 45),
                (self.rect.centerx - 30, GROUND - 12, 60, 24)
            )
            pygame.draw.circle(
                screen, (145, 100, 55),
                (self.rect.centerx, GROUND - 5), 7
            )
            return

        x = self.rect.centerx
        bottom = self.rect.bottom

        body_color = WHITE if self.hit_flash > 0 else self.color
        skin_color = WHITE if self.hit_flash > 0 else (255, 205, 160)
        leg_color = WHITE if self.hit_flash > 0 else (35, 35, 45)

        direction = self.facing
        swing = int(math.sin(self.walk_frame) * 15)

        if self.parry_timer > 0:
            pygame.draw.circle(
                screen, CYAN,
                (x, bottom - 45), 55, 5
            )

        head_y = bottom - 76
        shoulder_y = bottom - 57
        hip_y = bottom - 28

        if self.low_gravity_timer > 0:
            pygame.draw.circle(screen, CYAN, (x, bottom - 40), 48, 3)

        pygame.draw.circle(screen, skin_color, (x, head_y), 15)
        pygame.draw.circle(
            screen, (20, 20, 20),
            (x + direction * 6, head_y - 2), 2
        )

        pygame.draw.rect(
            screen, body_color,
            (x - 14, bottom - 61, 28, 36),
            border_radius=5
        )

        arm_length = 80 if self.character_type == "burrower" else 65

        if self.attack_timer > 0 and self.attack_type == "punch":
            pygame.draw.line(
                screen, body_color,
                (x, shoulder_y),
                (x + direction * arm_length, shoulder_y - 5), 11
            )
            pygame.draw.circle(
                screen, skin_color,
                (x + direction * arm_length, shoulder_y - 5), 7
            )
            pygame.draw.line(
                screen, body_color,
                (x, shoulder_y),
                (x - direction * 20, shoulder_y + 15), 9
            )

        elif self.blocking:
            pygame.draw.line(
                screen, body_color,
                (x - 8, shoulder_y),
                (x + direction * 18, shoulder_y - 22), 10
            )
            pygame.draw.line(
                screen, body_color,
                (x + 8, shoulder_y),
                (x + direction * 25, shoulder_y - 8), 10
            )
            pygame.draw.circle(
                screen, YELLOW,
                (x + direction * 22, shoulder_y - 15), 5
            )

        else:
            pygame.draw.line(
                screen, body_color,
                (x - 10, shoulder_y),
                (x - 22 + swing, bottom - 35), 9
            )
            pygame.draw.line(
                screen, body_color,
                (x + 10, shoulder_y),
                (x + 22 - swing, bottom - 35), 9
            )

        if self.attack_timer > 0 and self.attack_type == "kick":
            pygame.draw.line(
                screen, leg_color,
                (x + direction * 5, hip_y),
                (x + direction * 48, hip_y + 5), 12
            )
            pygame.draw.line(
                screen, leg_color,
                (x - 5, hip_y), (x - 10, bottom), 11
            )
            pygame.draw.circle(
                screen, leg_color,
                (x + direction * 48, hip_y + 5), 7
            )
            pygame.draw.circle(
                screen, leg_color, (x - 10, bottom), 6
            )
        else:
            pygame.draw.line(
                screen, leg_color,
                (x - 7, hip_y),
                (x - 12 + swing, bottom), 11
            )
            pygame.draw.line(
                screen, leg_color,
                (x + 7, hip_y),
                (x + 12 - swing, bottom), 11
            )
            pygame.draw.circle(
                screen, leg_color,
                (x - 12 + swing, bottom), 6
            )
            pygame.draw.circle(
                screen, leg_color,
                (x + 12 - swing, bottom), 6
            )

        if self.character_type == "burrower" and self.lunge_cooldown == 0:
            font = pygame.font.SysFont(None, 22)
            text = font.render("READY TO LUNGE", True, GREEN)
            screen.blit(text, (x - text.get_width() // 2, bottom - 125))

        if self.character_type == "scrapper" and self.parry_cooldown == 0:
            font = pygame.font.SysFont(None, 22)
            text = font.render("PREPARED TO PARRY", True, CYAN)
            screen.blit(text, (x - text.get_width() // 2, bottom - 125))

        if self.character_type == "standard" and self.special_cooldown == 0:
            font = pygame.font.SysFont(None, 22)
            text = font.render("READY TO USE GRAVITY", True, CYAN)
            screen.blit(text, (x - text.get_width() // 2, bottom - 145))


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
        pygame.draw.circle(screen, RED, self.rect.center, 15)
        pygame.draw.circle(screen, ORANGE, self.rect.center, 11)
        pygame.draw.circle(screen, YELLOW, self.rect.center, 6)


class Boss:
    """Computer-controlled boss used only in Boss Mode."""

    def __init__(self, x):
        self.rect = pygame.Rect(x, GROUND - 150, 100, 150)

        self.health = BOSS_HEALTH
        self.max_health = BOSS_HEALTH

        self.color = DARK_PURPLE
        self.facing = -1
        self.hit_flash = 0
        self.is_burrowed = False
        self.blocking = False

        self.attack_timer = 0
        self.attack_type = ""
        self.punch_reach = 0
        self.kick_reach = 0
        self.punch_damage = 0
        self.kick_damage = 0

        self.rage = False
        self.walk_frame = 0
        self.difficulty_level = 0

        self.set_difficulty(0)

        self.fireball_cooldown = self.fireball_cooldown_max
        self.slam_cooldown = self.slam_cooldown_max

        self.slam_windup = 0
        self.slam_active = 0
        self.slam_has_hit = False
        self.stun_timer = 0

    def set_difficulty(self, wins):
        self.difficulty_level = wins

        self.speed = BOSS_SPEED + wins * 0.35

        self.fireball_cooldown_max = max(
            30, BOSS_FIREBALL_COOLDOWN - wins * 8
        )

        self.slam_cooldown_max = max(
            35, BOSS_SLAM_COOLDOWN - wins * 8
        )

    def reset(self):
        self.rect.topleft = (WIDTH - 300, GROUND - 150)

        self.health = BOSS_HEALTH
        self.max_health = BOSS_HEALTH

        self.facing = -1
        self.hit_flash = 0
        self.rage = False
        self.walk_frame = 0
        self.stun_timer = 0
        self.slam_windup = 0
        self.slam_active = 0
        self.slam_has_hit = False

        self.set_difficulty(self.difficulty_level)

        self.fireball_cooldown = self.fireball_cooldown_max
        self.slam_cooldown = self.slam_cooldown_max

    def update(self, target, fireballs):
        if self.health <= 0:
            self.stun_timer -= 1
            return

        if self.health <= BOSS_RAGE_HEALTH and not self.rage:
            self.rage = True

            if self.rect.centerx < WIDTH // 2:
                target.rect.left = WIDTH - target.rect.width
            else:
                target.rect.left = 0

            target.rect.bottom = GROUND
            target.velocity_y = 0

        if self.rage:
            self.speed = BOSS_RAGE_SPEED + self.difficulty_level * 0.35
        else:
            self.speed = BOSS_SPEED + self.difficulty_level * 0.35

        if self.hit_flash > 0:
            self.hit_flash -= 1

        if self.fireball_cooldown > 0:
            self.fireball_cooldown -= 1

        if self.slam_cooldown > 0:
            self.slam_cooldown -= 1

        dx = target.rect.centerx - self.rect.centerx
        self.facing = 1 if dx > 0 else -1
        distance = abs(dx)

        if distance > 175 and self.slam_windup == 0:
            self.rect.x += self.facing * self.speed
            self.walk_frame += 0.12

        self.rect.left = max(0, self.rect.left)
        self.rect.right = min(WIDTH, self.rect.right)

        # Fireball attack
        if self.fireball_cooldown == 0 and distance >= 150:
            fireballs.append(
                Fireball(
                    self.rect.centerx + self.facing * 55,
                    self.rect.centery - 15,
                    self.facing,
                    self
                )
            )

            if self.rage:
                self.fireball_cooldown = min(
                    self.fireball_cooldown_max,
                    BOSS_RAGE_FIREBALL_COOLDOWN
                )
            else:
                self.fireball_cooldown = self.fireball_cooldown_max

        # Ground slam
        if (distance <= BOSS_SLAM_RANGE
                and self.slam_cooldown == 0
                and self.slam_windup == 0):

            self.slam_windup = BOSS_SLAM_WINDUP
            self.slam_has_hit = False

        if self.slam_windup > 0:
            self.slam_windup -= 1

            if self.slam_windup == 0:
                self.slam_active = 12

                if self.rage:
                    self.slam_cooldown = min(
                        self.slam_cooldown_max,
                        BOSS_RAGE_SLAM_COOLDOWN
                    )
                else:
                    self.slam_cooldown = self.slam_cooldown_max

        if self.slam_active > 0:
            self.slam_active -= 1

            if not self.slam_has_hit and not target.is_burrowed:
                if (abs(target.rect.centerx - self.rect.centerx) <= BOSS_SLAM_RANGE
                        and target.rect.bottom >= GROUND - 10):

                    # Check if player successfully parries
                    if target.parry_timer > 0:

                        # Successful parry!
                        self.stun_timer = 90
                        self.slam_active = 0

                    else:
                        damage = (
                            BOSS_RAGE_SLAM_DAMAGE
                            if self.rage
                            else BOSS_SLAM_DAMAGE
                        )

                        target.health = max(0, target.health - damage)
                        target.hit_flash = 10

                    self.slam_has_hit = True

    def draw(self, screen):
        x = self.rect.centerx
        bottom = self.rect.bottom

        body = (
            WHITE if self.hit_flash > 0
            else (190, 35, 55) if self.rage
            else self.color
        )

        if self.slam_windup > 0:
            pygame.draw.ellipse(
                screen, ORANGE,
                (x - BOSS_SLAM_RANGE, GROUND - 14,
                 BOSS_SLAM_RANGE * 2, 28), 4
            )

        if self.slam_active > 0:
            pygame.draw.ellipse(
                screen, YELLOW,
                (x - BOSS_SLAM_RANGE, GROUND - 20,
                 BOSS_SLAM_RANGE * 2, 40), 7
            )

        pygame.draw.rect(
            screen, body,
            (x - 42, bottom - 112, 84, 95),
            border_radius=16
        )

        pygame.draw.circle(screen, body, (x, bottom - 130), 35)

        pygame.draw.polygon(
            screen, YELLOW,
            [(x - 27, bottom - 151),
             (x - 48, bottom - 185),
             (x - 10, bottom - 166)]
        )

        pygame.draw.polygon(
            screen, YELLOW,
            [(x + 27, bottom - 151),
             (x + 48, bottom - 185),
             (x + 10, bottom - 166)]
        )

        pygame.draw.circle(
            screen, YELLOW,
            (x + self.facing * 13, bottom - 135), 6
        )

        pygame.draw.circle(
            screen, YELLOW,
            (x - self.facing * 13, bottom - 135), 6
        )

        pygame.draw.line(
            screen, body,
            (x - 35, bottom - 95),
            (x - 65, bottom - 42), 19
        )

        pygame.draw.line(
            screen, body,
            (x + 35, bottom - 95),
            (x + 65, bottom - 42), 19
        )

        pygame.draw.line(
            screen, body,
            (x - 20, bottom - 25),
            (x - 28, bottom), 20
        )

        pygame.draw.line(
            screen, body,
            (x + 20, bottom - 25),
            (x + 28, bottom), 20
        )

        if self.rage:
            pygame.draw.circle(
                screen, ORANGE,
                (x, bottom - 100), 75, 4
            )

            rage_text = pygame.font.SysFont(None, 28).render(
                "RAGE", True, RED
            )

            screen.blit(
                rage_text,
                (x - rage_text.get_width() // 2, bottom - 210)
            )