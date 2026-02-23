import pygame
import constants
import circleshape

class Shot(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius=constants.SHOT_RADIUS)

    def draw(self, screen):
        drawing = pygame.draw.circle(screen, "white", self.position, self.radius, constants.LINE_WIDTH)
        return drawing

    def update(self, dt):
        self.position += self.velocity * dt