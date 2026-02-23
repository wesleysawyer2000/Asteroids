import pygame
import random
import constants
import circleshape
from logger import log_event

class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        drawing = pygame.draw.circle(screen, "white", self.position, self.radius, constants.LINE_WIDTH)
        return drawing

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20, 50)
            new_radius = self.radius - constants.ASTEROID_MIN_RADIUS
            new_velocity1 = self.velocity.rotate(random_angle)
            new_velocity2 = self.velocity.rotate(-random_angle)

            new1 = Asteroid(x=self.position[0], y=self.position[1], radius=new_radius)
            new1.velocity = new_velocity1 * 1.2
            new2 = Asteroid(x=self.position[0], y=self.position[1], radius=new_radius)
            new2.velocity = new_velocity2 * 1.2

            return new1, new2
