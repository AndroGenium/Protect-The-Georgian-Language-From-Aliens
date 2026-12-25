import pygame
from settings import WINDOW_HEIGHT, WINDOW_WIDTH

class Earth(pygame.sprite.Sprite):

    def __init__(
        self,
        *groups,
        earth_image_import: pygame.Surface,
        scale,
        meteors_group: pygame.sprite.Group,
    ):
        super().__init__(*groups)
        width = round(earth_image_import.get_width() * scale[0])
        height = round(earth_image_import.get_height() * scale[1])

        self.image = pygame.transform.scale(earth_image_import, (width, height))
        self.rect = self.image.get_frect(midbottom=(WINDOW_WIDTH / 2, WINDOW_HEIGHT))
        self.meteors_group = meteors_group
        self.health = 100

    def update(self, *args):
        self.check_colision_with_meteor()

    def check_colision_with_meteor(self):
        colision = pygame.sprite.spritecollide(self, self.meteors_group, dokill=True)

        if(colision):
            self.health -= 12.5
        