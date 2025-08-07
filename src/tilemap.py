# src/tilemap.py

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
"""
Example of the neighbor offsets: 
[x][x][x]
[x][P][x]
[x][x][x]
P is the position of the tile we are checking, and x are the neighbors.
This is used to find all tiles around a given tile in the tilemap.
The offsets are relative to the tile's position, where (0, 0) is the tile itself.
"""

PHYSICS_TILES = {"grass", "stone"}


class TileMap:
    def __init__(self, tile_size: int = 16) -> None:
        self.tile_size = tile_size
        self.tilemap = {}
        self.offgrid_tiles = []

        for i in range(10):
            self.tilemap[f"{3 + i};10"] = {
                "type": "grass",
                "variant": 1,
                "pos": (3 + i, 10),
            }
            self.tilemap[f"10;{5 + i}"] = {
                "type": "stone",
                "variant": 1,
                "pos": (10, 5 + i),
            }

    def tiles_around(self, pos: tuple[float, float]) -> list[dict]:
        """Get a list of tiles around a given pixel position."""
        tiles = []
        # Convert pixel position to grid location
        tile_loc = (int(pos[0] // self.tile_size), int(pos[1] // self.tile_size))
        for offset in NEIGHBOR_OFFSETS:
            # Check neighbors using the string key format 'x;y'
            check_loc = f"{tile_loc[0] + offset[0]};{tile_loc[1] + offset[1]}"
            if check_loc in self.tilemap:
                tiles.append(self.tilemap[check_loc])
        return tiles

    def physical_rects_around(self, pos: tuple[float, float]) -> list[pygame.Rect]:
        """Get a list of physical pygame.Rects around a given position."""
        rects = []
        for tile in self.tiles_around(pos):
            if tile["type"] in PHYSICS_TILES:
                rects.append(
                    pygame.Rect(
                        tile["pos"][0] * self.tile_size,
                        tile["pos"][1] * self.tile_size,
                        self.tile_size,
                        self.tile_size,
                    )
                )
        return rects

    # The render method now accepts the surface and assets it needs
    def render(
        self, surface: pygame.Surface, assets: dict, offset: tuple[int, int] = (0, 0)
    ) -> None:
        """Draws all tiles onto a given surface."""
        for tile in self.offgrid_tiles:
            # Get the specific image from the provided assets dictionary
            tile_image = assets.get(tile["type"], {}).get(tile["variant"])
            if tile_image:
                tile_pos = (tile["pos"][0] - offset[0], tile["pos"][1] - offset[1])
                surface.blit(tile_image, tile_pos)

        for tile in self.tilemap.values():
            tile_image = list(assets[tile["type"]].values())[tile["variant"]]
            pixel_pos = (
                tile["pos"][0] * self.tile_size - offset[0],
                tile["pos"][1] * self.tile_size - offset[1],
            )
            surface.blit(tile_image, pixel_pos)
