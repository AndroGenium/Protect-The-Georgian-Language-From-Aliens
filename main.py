import math
import random
from os.path import join

import pygame

from settings import (
    BACKGROUND_COLOR_RGB,
    DISPLAY_CAPTION,
    FRAME_RATE,
    METEOR_EVENT_TIME,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
)
from Sprites.earth import Earth
from Sprites.meteor import Meteor
from Sprites.player import Player
from Sprites.star import Star


def generate_spread_out_image_grid(surf: pygame.Surface, stretch_x: float, stretch_y: float):
    image_width, image_height = surf.get_size()
    grid_rows_amount = math.floor(WINDOW_HEIGHT / (stretch_y * image_height))
    grid_columns_amount = math.floor(WINDOW_WIDTH / (stretch_x * image_width))
    height_per_grid_block = WINDOW_HEIGHT / grid_rows_amount
    width_per_grid_block = WINDOW_WIDTH / grid_columns_amount

    return width_per_grid_block, grid_columns_amount, height_per_grid_block, grid_rows_amount


def generate_stars_in_background(
    star_import: pygame.Surface,
    stretch_x_weight: float,
    stretch_y_weight: float,
    star_spawn_probability: float,
    all_sprites_group: pygame.sprite.Group,
    stars_group: pygame.sprite.Group,
):
    if stretch_x_weight < 1 or stretch_y_weight < 1:
        print("x/y stretch must be >= 1")
        return
    if star_spawn_probability > 1 or star_spawn_probability <= 0:
        print("probability must be [0;1]")
        return

    width_grid_block, grid_columns_amount, height_grid_block, grid_rows_amount = (
        generate_spread_out_image_grid(star_import, stretch_x_weight, stretch_y_weight)
    )

    for column_number in range(grid_columns_amount):
        for row_number in range(grid_rows_amount):
            if random.random() > star_spawn_probability:
                continue

            block_x_range = (
                width_grid_block * column_number,
                width_grid_block * (column_number + 1),
            )
            block_y_range = (
                height_grid_block * row_number,
                height_grid_block * (row_number + 1),
            )
            block_padding = star_import.get_width() / 2

            x_range = (block_x_range[0] + block_padding, block_x_range[1] - block_padding)
            y_range = (block_y_range[0] + block_padding, block_y_range[1] - block_padding)
            rand_x = random.uniform(*x_range)
            rand_y = random.uniform(*y_range)
            Star(
                all_sprites_group,
                stars_group,
                star_image_import=star_import,
                star_pos=(rand_x, rand_y),
            )


def draw_health_bar(surface: pygame.Surface, health: float, max_health: float):
    x, y = 40, 40
    width, height = 450, 60
    fill_width = math.floor(width * health / max_health)

    pygame.draw.rect(surface, (80, 20, 20), (x, y, width, height))
    pygame.draw.rect(surface, (40, 200, 80), (x, y, fill_width, height))
    pygame.draw.rect(surface, (255, 255, 255), (x, y, width, height), 2)


def main():
    #pygame initial setup
    pygame.init()
    display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption(DISPLAY_CAPTION)
    clock = pygame.time.Clock()

    #imports
    meteor_import = pygame.image.load(join("images", "meteor.png")).convert_alpha()
    laser_import = pygame.image.load(join("images", "laser.png")).convert_alpha()
    star_import = pygame.image.load(join("images", "star.png")).convert_alpha()
    earth_import = pygame.image.load(join("images", "Earth.png")).convert_alpha()
    player_import = pygame.image.load(join("images", "player.png")).convert_alpha()
    last_meteor_pos = random.uniform(WINDOW_WIDTH - 200, WINDOW_WIDTH + 200)

    #sprite groups
    all_sprites = pygame.sprite.Group()
    meteors_group = pygame.sprite.Group()
    stars_group = pygame.sprite.Group()
    lasers_group = pygame.sprite.Group()
    player_group = pygame.sprite.Group()
    earth_group = pygame.sprite.Group()

    #first generate stars
    generate_stars_in_background(
        star_import,
        stretch_x_weight=5,
        stretch_y_weight=7,
        star_spawn_probability=0.443,
        all_sprites_group=all_sprites,
        stars_group=stars_group,
    )


    #then player is generated
    Player(
        all_sprites,
        player_group,
        player_image_import=player_import,
        laser_image_import=laser_import,
        all_sprites_group=all_sprites,
        lasers_group=lasers_group,
        meteors_group=meteors_group,
    )

    #then earth
    earth = Earth(
        all_sprites,
        earth_group,
        earth_image_import=earth_import,
        scale=(2, 1.5),
        meteors_group=meteors_group,
    )


    #finnally meteors
    meteor_event = pygame.event.custom_type()
    pygame.time.set_timer(meteor_event, METEOR_EVENT_TIME)
    running = True

    #the update loop
    while running:
        dt = clock.tick(FRAME_RATE) / 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False
            elif event.type == meteor_event:
                meteor = Meteor(
                    all_sprites,
                    meteors_group,
                    meteor_image_import=meteor_import,
                    last_x=last_meteor_pos,
                )
                last_meteor_pos = meteor.rect.centerx

        all_sprites.update(dt)
        display_surface.fill(BACKGROUND_COLOR_RGB)
        all_sprites.draw(display_surface)
        draw_health_bar(display_surface, earth.health, 100)
        pygame.display.update()
    
    pygame.quit()

if __name__ == "__main__":
    main()

