from circleshape import *
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "red", self.position, self.radius, 2)
    
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        new_angle = random.uniform(20, 50)
        new_asteroid1_angle = self.velocity.rotate(new_angle)
        new_asteroid2_angle = self.velocity.rotate(-new_angle)
        new_asteroid1_radius = self.radius - ASTEROID_MIN_RADIUS
        new_asteroid2_radius = self. radius - ASTEROID_MIN_RADIUS
        new_asteroid1 = Asteroid(self.position.x, self.position.y, new_asteroid1_radius)
        new_asteroid2 = Asteroid(self.position.x, self.position.y, new_asteroid2_radius)
        new_asteroid1.velocity = new_asteroid1_angle * 1.2
        new_asteroid2.velocity = new_asteroid2_angle * 1.2
        return new_asteroid1, new_asteroid2
    
