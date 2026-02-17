from circleshape import *
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle_change = random.uniform(20,50)
            angle1 = self.velocity.rotate(angle_change)
            angle2 = self.velocity.rotate(-angle_change)
            new_rad = self.radius - ASTEROID_MIN_RADIUS
            first_asteroid = Asteroid(self.position[0], self.position[1], new_rad)
            first_asteroid.velocity = angle1 * 1.2
            second_asteroid = Asteroid(self.position[0], self.position[1], new_rad)
            second_asteroid.velocity = angle2 * 1.2