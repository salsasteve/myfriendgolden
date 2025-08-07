from typing import Any

import pygame

NEIGHBOR_OFFSETS = [
    (0, 0),
    (0, 1),
    (1, 0),
    (1, 1),
    (1, -1),
    (-1, 1),
    (0, -1),
    (-1, 0),
    (-1, -1),
]

PHYSICS_TILES = {"grass", "stone"}


class TileMap:
    def __init__(self, tile_size: int = 16) -> None:
        self.tile_size = tile_size
        self.tilemap: dict[str, dict[str, Any]] = {}
        self.offgrid_tiles: list[dict[str, Any]] = []

        for i in range(10):
            self.tilemap[f"{3 + i};10"] = {
                "type": "grass",
                "variant": "1",  # Use string for consistency
                "pos": (3 + i, 10),
            }
            self.tilemap[f"10;{5 + i}"] = {
                "type": "stone",
                "variant": "1",  # Use string for consistency
                "pos": (10, 5 + i),
            }

    def tiles_around(self, pos: tuple[float, float]) -> list[dict[str, Any]]:
        """Get a list of tiles around a given pixel position."""
        tiles = []
        tile_loc = (int(pos[0] // self.tile_size), int(pos[1] // self.tile_size))
        for offset in NEIGHBOR_OFFSETS:
            check_loc = f"{tile_loc[0] + offset[0]};{tile_loc[1] + offset[1]}"
            if check_loc in self.tilemap:
                tiles.append(self.tilemap[check_loc])
        return tiles

    def physical_rects_around(self, pos: tuple[float, float]) -> list[pygame.Rect]:
        """Get a list of physical pygame.Rects around a given position."""
        rects = []
        for tile in self.tiles_around(pos):
            if tile["type"] in PHYSICS_TILES:
                tile_pos = tile["pos"]
                rects.append(
                    pygame.Rect(
                        tile_pos[0] * self.tile_size,
                        tile_pos[1] * self.tile_size,
                        self.tile_size,
                        self.tile_size,
                    )
                )
        return rects

    def render(
        self,
        surface: pygame.Surface,
        assets: dict[str, dict[str, pygame.Surface]],
        offset: tuple[int, int] = (0, 0),
    ) -> None:
        """Draws all tiles onto a given surface."""
        for tile in self.offgrid_tiles:
            tile_type = str(tile["type"])
            variant = str(tile["variant"])

            if tile_type in assets and variant in assets[tile_type]:
                tile_image = assets[tile_type][variant]
                tile_pos = tile["pos"]
                render_pos = (tile_pos[0] - offset[0], tile_pos[1] - offset[1])
                surface.blit(tile_image, render_pos)

        for tile in self.tilemap.values():
            tile_type = str(tile["type"])
            variant = str(tile["variant"])  # Keep as string

            if tile_type in assets and variant in assets[tile_type]:
                tile_image = assets[tile_type][variant]
                tile_pos = tile["pos"]
                pixel_pos = (
                    tile_pos[0] * self.tile_size - offset[0],
                    tile_pos[1] * self.tile_size - offset[1],
                )
                surface.blit(tile_image, pixel_pos)
