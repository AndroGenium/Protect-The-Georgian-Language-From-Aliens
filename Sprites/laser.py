import pygame

class Laser(pygame.sprite.Sprite):
    laser_speed = 1500

    def __init__(
        self,
        *groups,
        laser_image_import: pygame.Surface,
        laser_pos: pygame.math.Vector2,
        meteors_group: pygame.sprite.Group,
    ):
        super().__init__(*groups)
        self.image = laser_image_import
        self.rect = self.image.get_frect(midbottom = laser_pos)
        self.meteors_group = meteors_group

    def update(self,_dt):
        self.check_colision_with_meteor()
        self.check_movement_next_step(_dt)

    def check_movement_next_step(self,_dt):
        laser_next_step = self.rect.bottom - _dt * self.laser_speed   

        if laser_next_step > 0:
            self.rect.bottom = laser_next_step
        else:
            self.kill() 

    def check_colision_with_meteor(self):
        colision = pygame.sprite.spritecollide(self, self.meteors_group, dokill=True)

        if(colision):
            self.kill()