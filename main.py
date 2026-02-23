import pygame
import constants
import circleshape
import asteroid
import asteroidfield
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
    updatable_group = pygame.sprite.Group()
    drawable_group = pygame.sprite.Group()
    asteroids_group = pygame.sprite.Group()

    # Group Items
    player.Player.containers = (updatable_group, drawable_group)
    asteroid.Asteroid.containers = (updatable_group, drawable_group, asteroids_group)
    asteroidfield.AsteroidField.containers = (updatable_group,)

    # Initialize Items
    player1 = player.Player(x=constants.SCREEN_WIDTH / 2, y=constants.SCREEN_HEIGHT / 2)
    asteroidfield1 = asteroidfield.AsteroidField()

    # Infinite Game Loop
    while True:
        log_state()

        for event in pygame.event.get():

            # Enable Exit Button
            if event.type == pygame.QUIT:
                return

        for item in updatable_group:
            item.update(dt)

        screen.fill("black")

        for item in drawable_group:
            item.draw(screen)

        pygame.display.flip()

        dt = clock.tick(60) / 1000



if __name__ == "__main__":
    main()
