import pygame
import constants
import CircleShape
import player
from logger import log_state



def main():

    # Start Messages
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")

    # Start Game
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    # Groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    # Group Items
    player.Player.containers = (updatable, drawable)

    # Initialize Player
    player1 = player.Player(x=constants.SCREEN_WIDTH / 2, y=constants.SCREEN_HEIGHT / 2)

    # Infinite Game Loop
    while True:
        log_state()

        for event in pygame.event.get():

            # Enable Exit Button
            if event.type == pygame.QUIT:
                return

        screen.fill("black")

        for item in drawable:
            item.draw(screen)
        for item in updatable:
            item.update(dt)

        pygame.display.flip()




        clock.tick(60)
        dt = clock.tick(60) / 1000



if __name__ == "__main__":
    main()
