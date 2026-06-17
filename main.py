from shot import *
from logger import log_event
from asteroid import *
from asteroidfield import *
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
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Player.containers = (updatable, drawable)
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    BLACK = (0, 0, 0)
    star_ship = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        for x in updatable:
            x.update(dt)
        for x in asteroids:
            if CircleShape.collides_with(x, star_ship):
                log_event("player_hit")
                print("game over")
                sys.exit()
            for shot in shots:
                if CircleShape.collides_with(shot, x) == True:
                    log_event("asteroid_shot")
                    x.split()
                    shot.kill()
        screen.fill(BLACK)
        
        for x in drawable:
            x.draw(screen)
        pygame.display.flip()
        dt = time.tick(60) / 1000
if __name__ == "__main__":
    main()
