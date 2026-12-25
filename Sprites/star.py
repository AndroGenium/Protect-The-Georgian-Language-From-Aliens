import pygame

class Star(pygame.sprite.Sprite):

    def __init__(self, *groups, star_image_import, star_pos):
        super().__init__(*groups)
        self.image = star_image_import
        self.rect = self.image.get_frect(center = star_pos)
    def update(self, *args,):
        pass
        # return super().update(*args)
