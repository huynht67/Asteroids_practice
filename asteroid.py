import pygame
import random
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", (int(self.position.x), int(self.position.y)), self.radius, 2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()  # Always destroy the current asteroid

        if self.radius <= ASTEROID_MIN_RADIUS:
            return  # Small asteroid → just disappear, no split

        # Log the split event
        log_event("asteroid_split")

        # Random angle offset between 20 and 50 degrees
        angle = random.uniform(20, 50)

        # First new asteroid velocity: rotate original by +angle, slightly faster
        vel1 = self.velocity.rotate(angle) * 1.2

        # Second new asteroid velocity: rotate original by -angle, slightly faster
        vel2 = self.velocity.rotate(-angle) * 1.2

        # New radius = old radius - min radius
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # Spawn two new asteroids at same position
        Asteroid(self.position.x, self.position.y, new_radius).velocity = vel1
        Asteroid(self.position.x, self.position.y, new_radius).velocity = vel2