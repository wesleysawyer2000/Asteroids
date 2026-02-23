import pygame
import constants
import shot
import circleshape

class Player(circleshape.CircleShape):

    def __init__(self, x, y):
        super().__init__(x, y, radius=constants.PLAYER_RADIUS)
        self.rotation = 0
        self.cooldown = 0

    # Player Shape
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    # Draw Player
    def draw(self, screen):
        drawing = pygame.draw.polygon(screen, "white", self.triangle(), constants.LINE_WIDTH)
        return drawing

    # Rotate Method
    def rotate(self, dt):
        self.rotation += constants.PLAYER_TURN_SPEED * dt

    # Move Method
    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * constants.PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    # Shoot Method
    def shoot(self):
        if self.cooldown > 0:
            pass
        else:
            self.cooldown = constants.PLAYER_SHOOT_COOLDOWN_SECONDS
            shot1 = shot.Shot(x=self.position[0], y=self.position[1], radius=constants.SHOT_RADIUS)
            direction = pygame.Vector2(0, 1).rotate(self.rotation)
            shot1.velocity = direction * constants.PLAYER_SHOOT_SPEED

    # Key Bindings
    def update(self, dt):
        keys = pygame.key.get_pressed()
        self.cooldown -= dt

        # Move
        if keys[pygame.K_s]:
            self.move(dt * -1)
        if keys[pygame.K_w]:
            self.move(dt)

        # Turn
        if keys[pygame.K_a]:
            self.rotate(dt * -1)
        if keys[pygame.K_d]:
            self.rotate(dt)

        # Shoot
        if keys[pygame.K_SPACE]:
            self.shoot()