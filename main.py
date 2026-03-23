import pygame
import constants
from logger import log_state
import player


def main():
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    print(f"""Starting Asteroids with pygame version: {pygame.version.ver}
        Screen width: {constants.SCREEN_WIDTH}
        Screen height: {constants.SCREEN_HEIGHT}""")
    
    character = player.Player(constants.SCREEN_WIDTH/2, constants.SCREEN_HEIGHT/2)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        character.draw(screen)
        character.update(dt)
        pygame.display.flip()
        frames = clock.tick(60)
        dt = frames/1000


if __name__ == "__main__":
    main()
