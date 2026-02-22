import pygame
import constants
from logger import log_state



def main():

    # Start Messages
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")

    # Start Game
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))

    # Infinite Game Loop
    while True:
        log_state()

        for event in pygame.event.get():

            # Enable Exit Button
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        pygame.display.flip()



if __name__ == "__main__":
    main()
