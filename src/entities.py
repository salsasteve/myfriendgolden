# src/entities.py

import pygame
from tilemap import TileMap


class PhysicalEntity:
    """
    Represents an object in the game affected by physics (collisions and gravity).
    """

    def __init__(self, e_type: str, pos: tuple[int, int], size: tuple[int, int]):
        self.type = e_type
        self.pos = list(pos)
        self.size = size
        self.velocity = [0, 0]
        self.collisions = {"up": False, "down": False, "left": False, "right": False}

    def rect(self) -> pygame.Rect:
        """Returns the entity's current position and size as a pygame.Rect."""
        return pygame.Rect(self.pos[0], self.pos[1], self.size[0], self.size[1])

    # The main update method now orchestrates the physics steps.
    def update(self, tilemap: TileMap, movement: tuple[int, int] = (0, 0)):
        """Updates the entity's state for one frame."""
        # 0. Reset collision states for the frame
        self.collisions = {"up": False, "down": False, "left": False, "right": False}
        # 1. Calculate the total movement for this frame
        x_movement = movement[0] + self.velocity[0]
        y_movement = movement[1] + self.velocity[1]

        # 2. Handle movement and collisions for each axis separately
        self._handle_x_collision(tilemap, x_movement)
        self._handle_y_collision(tilemap, y_movement)

        # 3. Apply gravity for the next frame
        self._apply_gravity()

    # The render method is already small and focused.
    def render(
        self,
        surf: pygame.Surface,
        asset: pygame.Surface,
        offset: tuple[int, int] = (0, 0),
    ):
        """Draws the entity onto a surface."""
        render_pos = (self.pos[0] - offset[0], self.pos[1] - offset[1])
        surf.blit(asset, render_pos)

    def _handle_x_collision(self, tilemap: TileMap, x_movement: float):
        """Handles horizontal movement and collision detection."""
        self.pos[0] += x_movement
        entity_rect = self.rect()

        for rect in tilemap.physical_rects_around(self.pos):
            if entity_rect.colliderect(rect):
                if x_movement > 0:  # Moving right
                    entity_rect.right = rect.left
                    self.collisions["right"] = True
                if x_movement < 0:  # Moving left
                    entity_rect.left = rect.right
                    self.collisions["left"] = True
                self.pos[0] = entity_rect.x

    def _handle_y_collision(self, tilemap: TileMap, y_movement: float):
        """Handles vertical movement and collision detection."""
        self.pos[1] += y_movement
        entity_rect = self.rect()

        for rect in tilemap.physical_rects_around(self.pos):
            if entity_rect.colliderect(rect):
                if y_movement > 0:  # Moving down
                    entity_rect.bottom = rect.top
                    self.collisions["down"] = True
                if y_movement < 0:  # Moving up
                    entity_rect.top = rect.bottom
                    self.collisions["up"] = True
                self.pos[1] = entity_rect.y

    def _apply_gravity(self, gravity: float = 0.1, terminal_velocity: float = 5.0):
        """Applies gravity to the entity's vertical velocity."""
        self.velocity[1] = min(terminal_velocity, self.velocity[1] + gravity)
        if self.collisions["down"] or self.collisions["up"]:
            self.velocity[1] = 0
