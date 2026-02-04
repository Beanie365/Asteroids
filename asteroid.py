import pygame
from constants import *
from circleshape import *
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)

    def update(self, dt):
        self.position +=(self.velocity * dt)

    def split(self):
        pygame.sprite.Sprite.kill(self)
        if self.radius<=ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        old_radius = self.radius
        angle = random.uniform(20,50)
        old_velocity = self.velocity.rotate(angle)
        first_asteroid_velocity =old_velocity
        second_asteroid_velocity = -old_velocity
        new_radius = old_radius - ASTEROID_MIN_RADIUS
        asteroid_one = Asteroid(self.position.x,self.position.y,new_radius)
        asteroid_two = Asteroid(self.position.x,self.position.y,new_radius)
        asteroid_one.velocity = first_asteroid_velocity*1.2
        asteroid_two.velocity = second_asteroid_velocity*1.2

        