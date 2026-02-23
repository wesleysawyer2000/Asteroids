import pygame
import constants
import circleshape
import asteroid
import asteroidfield
import player
import shot
from logger import log_state
from logger import log_event
import sys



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
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Group Items
    player.Player.containers = (updatable, drawable)
    asteroid.Asteroid.containers = (updatable, drawable, asteroids)
    asteroidfield.AsteroidField.containers = (updatable,)
    shot.Shot.containers = (updatable, drawable, shots)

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

        for item in updatable:
            item.update(dt)

        for item in asteroids:
            collision = item.collides_with(player1)
            if collision == True:
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        screen.fill("black")

        for item in drawable:
            item.draw(screen)

        pygame.display.flip()

        dt = clock.tick(60) / 1000



if __name__ == "__main__":
    main()
