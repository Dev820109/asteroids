import pygame
from circleshape import *
from constants import *
from shot import *
class Player(CircleShape):

    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.x = x
        self.y = y
        self.rotation = 0
        self.shot_timer = 0


        # in the Player class
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        player_geo = self.triangle()
        pygame.draw.polygon(screen, "white", player_geo, LINE_WIDTH)
        
    def rotate(self, dt):
        if dt > 0.000:
            self.rotation += PLAYER_TURN_SPEED * dt
        else:
            self.rotation += PLAYER_TURN_SPEED * dt


    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()

        if self.shot_timer > 0:
            self.shot_timer -= dt

        if keys[pygame.K_w]:
            #move forward
            self.move(dt)

        if keys[pygame.K_s]:
            #move backward
            self.move(-dt)

        if keys[pygame.K_a]:
            #rotate counter clockwise
            self.rotate(-dt)

        if keys[pygame.K_d]:
            # rotate clockwise
            self.rotate(dt)

        if keys[pygame.K_SPACE]:
            self.shoot(dt)
    
    def shoot(self, dt):
        if self.shot_timer <= 0:
            shot = Shot(self.position.x, self.position.y)
            unit_vector = pygame.Vector2(0, 1)
            rotated_vector = unit_vector.rotate(self.rotation) * PLAYER_SHOOT_SPEED
            shot.velocity = rotated_vector
            self.shot_timer = PLAYER_SHOOT_COOLDOWN_SECONDS

