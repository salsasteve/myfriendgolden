import sys

import pygame

from animation import Animation
from clouds import Clouds
from entities import Player
from tilemap import TileMap
from utils import load_image, load_images


class Game:
    def __init__(self) -> None:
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
            "background": load_image("background.png"),
            "clouds": load_images("clouds/"),
            "player/idle": Animation(
                load_images("entities/player/idle"), image_duration=6
            ),
            "player/run": Animation(
                load_images("entities/player/run"), image_duration=4
            ),
            "player/jump": Animation(load_images("entities/player/jump")),
            "player/slide": Animation(load_images("entities/player/slide")),
            "player/wall_slide": Animation(load_images("entities/player/wall_slide")),
        }

        self.clouds = Clouds(self.assets["clouds"], count=16)
        self.player = Player((50, 50), (8, 15), self.assets)
        self.tilemap = TileMap(16)
        self.scroll = [0.0, 0.0]

    def run(self) -> None:
        while True:
            self._update_camera()
            self._update_game_objects()
            self._render_frame()
            self._handle_events()
            self._update_display()

    def _update_camera(self) -> None:
        """Update camera scrolling to follow player."""
        self.scroll[0] += (
            self.player.rect().centerx - self.display.get_width() / 2 - self.scroll[0]
        ) / 30
        self.scroll[1] += (
            self.player.rect().centery - self.display.get_height() / 2 - self.scroll[1]
        ) / 30

    def _update_game_objects(self) -> None:
        """Update all game objects."""
        self.clouds.update()
        player_movement = (self.movement[1] - self.movement[0], 0)
        self.player.update(self.tilemap, player_movement)

    def _render_frame(self) -> None:
        """Render all game objects to the display."""
        render_scroll = (int(self.scroll[0]), int(self.scroll[1]))

        self.display.blit(self.assets["background"], (0, 0))
        self.clouds.render(self.display, offset=render_scroll)
        self.tilemap.render(self.display, self.assets, offset=render_scroll)
        self.player.render(self.display, offset=render_scroll)

    def _handle_events(self) -> None:
        """Handle all pygame events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._handle_keydown(event)
            elif event.type == pygame.KEYUP:
                self._handle_keyup(event)

    def _handle_keydown(self, event: pygame.event.Event) -> None:
        """Handle key press events."""
        if event.key == pygame.K_a:
            self.movement[0] = True
        elif event.key == pygame.K_d:
            self.movement[1] = True
        elif event.key in (pygame.K_SPACE, pygame.K_w):
            self.player.velocity[1] = -3.0

    def _handle_keyup(self, event: pygame.event.Event) -> None:
        """Handle key release events."""
        if event.key == pygame.K_a:
            self.movement[0] = False
        elif event.key == pygame.K_d:
            self.movement[1] = False

    def _update_display(self) -> None:
        """Update the screen display."""
        self.screen.blit(pygame.transform.scale(self.display, self.screen.get_size()))
        pygame.display.update()
        self.clock.tick(60)
