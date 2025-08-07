# src/game.py

import sys
import pygame
from entities import PhysicalEntity
from utils import load_image, load_images
from tilemap import TileMap


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((800, 600))
        pygame.display.set_caption("Solz")
        self.display = pygame.Surface((320, 240))
        self.clock = pygame.time.Clock()
        self.movement = [False, False]

        self.assets = {
            "decor": load_images("tiles/decor"),
            "grass": load_images("tiles/grass"),
            "stone": load_images("tiles/stone"),
            "large_decor": load_images("tiles/large_decor"),
            "player": load_image("entities/player.png"),
        }

        self.player = PhysicalEntity("player", (50, 50), (8, 15))
        self.tilemap = TileMap(16)

        self.scroll = [0, 0]

    def run(self):
        while True:
            self.display.fill((135, 206, 235))

            self.tilemap.render(self.display, self.assets, offset=self.scroll)

            # Pass the tilemap to the player's update method
            player_movement = (self.movement[1] - self.movement[0], 0)
            self.player.update(self.tilemap, player_movement)

            # Pass the surface AND the correct asset to the player's render method
            self.player.render(self.display, self.assets["player"], offset=self.scroll)

            # --- Event Loop (no changes needed here) ---
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_a:
                        self.movement[0] = True
                    if event.key == pygame.K_d:
                        self.movement[1] = True
                    if event.key == pygame.K_SPACE or event.key == pygame.K_w:
                        self.player.velocity[1] = -3
                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_a:
                        self.movement[0] = False
                    if event.key == pygame.K_d:
                        self.movement[1] = False

            self.screen.blit(
                pygame.transform.scale(self.display, self.screen.get_size())
            )
            pygame.display.update()
            self.clock.tick(60)
