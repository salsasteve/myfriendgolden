import sys

import pygame

from tilemap import TileMap
from utils import load_images

RENDER_SCALE = 2.0


class Editor:
    def __init__(self) -> None:
        pygame.init()
        pygame.display.set_caption("Editor")
        self.screen = pygame.display.set_mode((640, 480))
        self.display = pygame.Surface((320, 240))
        self.clock = pygame.time.Clock()

        self.assets = {
            "decor": load_images("tiles/decor"),
            "grass": load_images("tiles/grass"),
            "stone": load_images("tiles/stone"),
            "large_decor": load_images("tiles/large_decor"),
        }
        self.movement = [False, False, False, False]
        self.tilemap = TileMap(16)
        self.scroll = [0, 0]
        self.tile_list = list(self.assets)
        self.tile_group = 0
        self.tile_variant = 0
        self.clicking = False
        self.right_clicking = False
        self.shift = False
        self.ongrid = True

    def run(self) -> None:
        while True:
            self._render_frame()
            self._handle_events()
            self._update_display()

    def _render_frame(self) -> None:
        """Render all game objects to the display."""
        self.display.fill((0, 0, 0))

        self.scroll[0] += (self.movement[1] - self.movement[0]) * 2
        self.scroll[1] += (self.movement[3] - self.movement[2]) * 2

        render_scroll = (int(self.scroll[0]), int(self.scroll[1]))
        self.tilemap.render(self.display, self.assets, offset=render_scroll)
        str_variant = str(self.tile_variant)  # Convert to string for dict access
        current_tile_img = self.assets[self.tile_list[self.tile_group]][str_variant].copy()
        current_tile_img.set_alpha(100) # Semi-transparent for preview

        mpos = pygame.mouse.get_pos()
        mpos = (mpos[0] / RENDER_SCALE, mpos[1] / RENDER_SCALE)
        tile_pos = (int((mpos[0] + self.scroll[0]) // self.tilemap.tile_size), int((mpos[1] + self.scroll[1]) // self.tilemap.tile_size))

        if self.ongrid:
                self.display.blit(current_tile_img, (tile_pos[0] * self.tilemap.tile_size - self.scroll[0], tile_pos[1] * self.tilemap.tile_size - self.scroll[1]))
        else:
            self.display.blit(current_tile_img, mpos)

        if self.clicking and self.ongrid:
            self.tilemap.tilemap[str(tile_pos[0]) + ';' + str(tile_pos[1])] = {'type': self.tile_list[self.tile_group], 'variant': self.tile_variant, 'pos': tile_pos}
        if self.right_clicking:
            tile_loc = str(tile_pos[0]) + ';' + str(tile_pos[1])
            if tile_loc in self.tilemap.tilemap:
                del self.tilemap.tilemap[tile_loc]

        self.display.blit(current_tile_img, (50, 50))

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
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self._handle_mouse_button_down(event)
            elif event.type == pygame.MOUSEBUTTONUP:
                self._handle_mouse_button_up(event)
            elif event.type == pygame.MOUSEWHEEL:
                self._handle_mouse_wheel(event)

    def _handle_keydown(self, event: pygame.event.Event) -> None:
        """Handle key press events."""
        if event.key == pygame.K_a:
            self.movement[0] = True
        elif event.key == pygame.K_d:
            self.movement[1] = True
        elif event.key == pygame.K_w:
            self.movement[2] = True
        elif event.key == pygame.K_s:
            self.movement[3] = True
        elif event.key == pygame.g:
            self.ongrid = not self.ongrid
            print(f"On grid: {self.ongrid}")
        elif event.key == pygame.K_LSHIFT or event.key == pygame.K_RSHIFT:
            self.shift = True

    def _handle_keyup(self, event: pygame.event.Event) -> None:
        """Handle key release events."""
        if event.key == pygame.K_a:
            self.movement[0] = False
        elif event.key == pygame.K_d:
            self.movement[1] = False
        elif event.key == pygame.K_w:
            self.movement[2] = False
        elif event.key == pygame.K_s:
            self.movement[3] = False
        elif event.key == pygame.K_LSHIFT or event.key == pygame.K_RSHIFT:
            self.shift = False
    
    def _handle_mouse_button_down(self, event: pygame.event.Event) -> None:
        """Handle mouse button events."""
        mpos = pygame.mouse.get_pos()
        if event.button == 1:  # Left click
            self.clicking = True
            if not self.ongrid:
                self.tilemap.offgrid_tiles.append({
                    'type': self.tile_list[self.tile_group],
                    'variant': self.tile_variant,
                    'pos': (mpos[0] + self.scroll[0], mpos[1] + self.scroll[1])
                })
        if event.button == 2:
            self.right_clicking = True
            print("Right2 click detected")
        if event.button == 3:
            self.right_clicking = True
            print("Right3 click detected")

    def _handle_mouse_wheel(self, event: pygame.event.Event) -> None:
        """Handle mouse wheel events."""
        if self.shift:
            if event.y > 0:  # Scroll up
                self.tile_variant = (self.tile_variant - 1) % len(self.assets[self.tile_list[self.tile_group]])
            elif event.y < 0:  # Scroll down
                self.tile_variant = (self.tile_variant + 1) % len(self.assets[self.tile_list[self.tile_group]])
        else:
            if event.y > 0:  # Scroll up
                self.tile_group = (self.tile_group - 1) % len(self.tile_list)
                self.tile_variant = 0
            elif event.y < 0:  # Scroll down
                self.tile_group = (self.tile_group + 1) % len(self.tile_list)
                self.tile_variant = 0

    def _handle_mouse_button_up(self, event: pygame.event.Event) -> None:
        """Handle mouse button events."""
        if event.button == 1:  # Left click
            self.clicking = False
        if event.button == 2:  # Right click
            self.right_clicking = False
        if event.button == 3:  # Right click
            self.right_clicking = False

    def _update_display(self) -> None:
        """Update the screen display."""
        self.screen.blit(pygame.transform.scale(self.display, self.screen.get_size()))
        pygame.display.update()
        self.clock.tick(60)


if __name__ == "__main__":
    editor = Editor()
    editor.run()