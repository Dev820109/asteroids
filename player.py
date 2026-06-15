import pygame
from circleshape import *
from constants import *
class Player(CircleShape):

    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.x = x
        self.y = y
        self.rotation = 0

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

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            #rotate counter clockwise
            self.rotate(-dt)

        if keys[pygame.K_d]:
            # rotate clockwise
            self.rotate(dt)
