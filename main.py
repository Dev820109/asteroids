from player import *
import sys
from logger import log_state
import pygame
from constants import *
def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
    pygame.init()
    dt = 0.0
    time = pygame.time.Clock()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    BLACK = (0, 0, 0)
    star_ship = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        star_ship.update(dt)
        screen.fill(BLACK)
        star_ship.draw(screen)
        pygame.display.flip()
        dt = time.tick(60) / 1000
if __name__ == "__main__":
    main()
