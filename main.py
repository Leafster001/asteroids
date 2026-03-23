import pygame
import constants
from logger import *
import player
import circleshape
import asteroid
import asteroidfield
import shot
import sys


def main():
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    print(f"""Starting Asteroids with pygame version: {pygame.version.ver}
        Screen width: {constants.SCREEN_WIDTH}
        Screen height: {constants.SCREEN_HEIGHT}""")
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    player.Player.containers = (updatable, drawable)
    asteroid.Asteroid.containers = (updatable, drawable, asteroids)
    asteroidfield.AsteroidField.containers = (updatable)
    shot.Shot.containers = (updatable, drawable, shots)

    character = player.Player(constants.SCREEN_WIDTH/2, constants.SCREEN_HEIGHT/2)
    field = asteroidfield.AsteroidField()

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        for drawing in drawable:
            drawing.draw(screen)
        updatable.update(dt)
        for spacerock in asteroids:
            if spacerock.collides_with(character) == True:
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for spacerock in asteroids:
            for bullet in shots:
                if bullet.collides_with(spacerock) == True:
                    log_event("asteroid_shot")
                    bullet.kill()
                    spacerock.split()
        pygame.display.flip()
        frames = clock.tick(60)
        dt = frames/1000


if __name__ == "__main__":
    main()
