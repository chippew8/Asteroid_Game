import pygame
import sys

from constants import *
from logger import log_state, log_event

from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.vernum}")
    print(f'Screen width: {SCREEN_WIDTH} \nScreen height: {SCREEN_HEIGHT}')

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    game_clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)

    AsteroidField.containers = (updatable)
    AsteroidField()
    
    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)

    # Gameloop
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("Black")
        updatable.update(dt)
        for items in asteroids:
            if player.collides_with(items):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        
        for items in asteroids:
            for bullets in shots:
                if items.collides_with(bullets):
                    log_event("asteroid_shot")
                    items.split()
                    bullets.kill()

        for items in drawable:
            items.draw(screen)
        pygame.display.flip()
        dt = game_clock.tick(60)/1000
        

if __name__ == "__main__":
    main()
