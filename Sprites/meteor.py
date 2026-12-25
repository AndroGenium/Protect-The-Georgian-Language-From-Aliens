import pygame
import random
from settings import WINDOW_HEIGHT, WINDOW_WIDTH


class Meteor(pygame.sprite.Sprite):
    meteor_speed = random.randrange(250,300)
    _isfalling = False

    def __init__(self, *groups, meteor_image_import, last_x):
        super().__init__(*groups)
        self.image = meteor_image_import
        self.rect = self.image.get_frect(center = self.generate_spread_out_meteor_positions(last_x))
        self.direction = pygame.math.Vector2(random.uniform(-0.5,0.5), 1)

    def update(self,_dt):
        meteor_next_step_top = self.rect.top + _dt *self.meteor_speed * self.direction.y

        

        if meteor_next_step_top < WINDOW_HEIGHT:
            self.rect.center += _dt * self.meteor_speed * self.direction
        else:
            self.kill()
        

    def generate_spread_out_meteor_positions(self, last_x):
        half_width = self.image.get_width() / 2
        left = half_width
        right = WINDOW_WIDTH - half_width
        min_gap = self.image.get_width() * 1.5

        x = random.uniform(left, right)
        for _ in range(10):
            candidate = random.uniform(left, right)
            if abs(candidate - last_x) >= min_gap:
                x = candidate
                break

        return (x, -self.image.get_height() / 2)