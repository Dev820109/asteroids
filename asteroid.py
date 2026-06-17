from logger import log_event
import random
from circleshape import *
from constants import *
import pygame
class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            degree = random.uniform(20, 50)
            a = self.velocity.rotate(degree)
            b = self.velocity.rotate(-degree)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            first_new = Asteroid(self.position.x, self.position.y, new_radius)
            second_new = Asteroid(self.position.x, self.position.y, new_radius)
            first_new.velocity = a * 1.2
            second_new.velocity = b * 1.2


