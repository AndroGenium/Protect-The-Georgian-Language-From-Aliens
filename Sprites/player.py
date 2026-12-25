import pygame
from Sprites.laser import Laser
from settings import WINDOW_HEIGHT, WINDOW_WIDTH


class Player(pygame.sprite.Sprite):

    player_speed = 700

    def __init__(
        self,
        *groups,
        player_image_import: pygame.Surface,
        laser_image_import: pygame.Surface,
        all_sprites_group: pygame.sprite.Group,
        lasers_group: pygame.sprite.Group,
        meteors_group: pygame.sprite.Group,
    ):
        super().__init__(*groups)
        self.player_direction = pygame.math.Vector2(0,0)
        self.image = player_image_import
        self.laser_image_import = laser_image_import
        self.all_sprites_group = all_sprites_group
        self.lasers_group = lasers_group
        self.meteors_group = meteors_group
        self.rect = self.image.get_frect(center=(WINDOW_WIDTH / 2, WINDOW_HEIGHT * 0.8))
        #cooldown
        self.time_laser_last_shot = None
        self.cooldown_duration = 200


    def update(self,_dt):
        self.player_movement(_dt)
        self.player_shooting()  

    def player_movement(self,_dt):
        keys = pygame.key.get_pressed()
        self.player_direction.x = int(keys[pygame.K_d]) - int(keys[pygame.K_a])
        self.player_direction.y = int(keys[pygame.K_s]) - int(keys[pygame.K_w])
        
        if self.player_direction.length_squared() > 0:  
            self.player_direction = self.player_direction.normalize()

        pos_update_y = self.player_direction.y * self.player_speed * _dt
        pos_update_x = self.player_direction.x * self.player_speed * _dt
        
        player_next_left = self.rect.left + pos_update_x
        player_next_right = self.rect.right + pos_update_x
        player_next_bottom = self.rect.bottom + pos_update_y
        player_next_top = self.rect.top + pos_update_y
        
        if (player_next_right >= WINDOW_WIDTH - 5) or (player_next_left <= 5):
            pos_update_x = 0
        if (player_next_top <= 5) or (player_next_bottom >= WINDOW_HEIGHT - 5):
            pos_update_y = 0

        self.rect.centerx += pos_update_x
        self.rect.centery += pos_update_y

    def player_shooting(self):
        time_right_now = pygame.time.get_ticks()
        can_shoot = self.check_if_can_shoot(time_right_now)

        recent_mouse_action = pygame.mouse.get_just_pressed()

        if recent_mouse_action[0] and can_shoot:
            Laser(
                self.all_sprites_group,
                self.lasers_group,
                laser_image_import=self.laser_image_import,
                laser_pos=self.rect.midtop,
                meteors_group=self.meteors_group,
            )
            self.time_laser_last_shot = time_right_now

    def check_if_can_shoot(self, time_in_checked_moment):
        
        if self.time_laser_last_shot == None:
            return True
        
        if time_in_checked_moment - self.time_laser_last_shot >= self.cooldown_duration:
            return True
        else:
            return False