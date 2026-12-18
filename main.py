import pygame
import sys
from shot import Shot
from asteroidfield import AsteroidField
from asteroid import Asteroid
from player import Player
from logger import log_state, log_event
from constants import SCREEN_WIDTH, SCREEN_HEIGHT


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0.0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = updatable
    Asteroid.containers = (asteroids, updatable, drawable)
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    field = AsteroidField()
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        for dr in drawable:
            dr.draw(screen)
        pygame.display.flip()
        updatable.update(dt)
        for a in asteroids:
            if Asteroid.collides_with(a, player):
                log_event("player_hit")
                print("Game over!")
                sys.exit(1)
            for shot in shots:
                if Asteroid.collides_with(a, shot):
                    log_event("asteroid_shot")
                    a.split()
                    Shot.kill(a)
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
