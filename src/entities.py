import pygame

from animation import Animation
from tilemap import TileMap


class PhysicalEntity:
    """
    Represents an object in the game affected by physics (collisions and gravity).
    """

    def __init__(
        self,
        e_type: str,
        pos: tuple[int, int],
        size: tuple[int, int],
        assets: dict[str, pygame.Surface],
    ) -> None:
        self.e_type = e_type
        self.pos = [float(pos[0]), float(pos[1])]  # Use floats for smoother movement
        self.size = size
        self.velocity = [0.0, 0.0]  # Use floats
        self.collisions = {"up": False, "down": False, "left": False, "right": False}

        self.action = ""
        self.animation_offset = (-3, -3)
        self.flip = False
        self.assets = assets
        self.set_action("idle")
        self.animation: "Animation"

    def set_action(self, action: str) -> None:
        """Sets the current action of the entity."""
        if action != self.action:
            self.action = action
            self.animation = self.assets[self.e_type + "/" + action].copy()

    def rect(self) -> pygame.Rect:
        """Returns the entity's current position and size as a pygame.Rect."""
        return pygame.Rect(
            int(self.pos[0]), int(self.pos[1]), self.size[0], self.size[1]
        )

    def update(self, tilemap: TileMap, movement: tuple[int, int] = (0, 0)) -> None:
        """Updates the entity's state for one frame."""
        # Reset collision states for the frame
        self.collisions = {"up": False, "down": False, "left": False, "right": False}

        # Calculate the total movement for this frame
        x_movement = float(movement[0]) + self.velocity[0]
        y_movement = float(movement[1]) + self.velocity[1]

        # Handle movement and collisions for each axis separately
        self._handle_x_collision(tilemap, x_movement)
        self._handle_y_collision(tilemap, y_movement)

        # Apply gravity for the next frame
        if x_movement > 0:
            self.flip = False
        elif x_movement < 0:
            self.flip = True
        self._apply_gravity()
        self.animation.update()

    def render(
        self,
        surface: pygame.Surface,
        offset: tuple[int, int] = (0, 0),
    ) -> None:
        """Draws the entity onto a surface."""
        x_animated_pos = self.pos[0] - offset[0] + self.animation_offset[0]
        y_animated_pos = self.pos[1] - offset[1] + self.animation_offset[1]
        surface.blit(
            pygame.transform.flip(self.animation.image(), self.flip, False),
            (x_animated_pos, y_animated_pos),
        )

    def _handle_x_collision(self, tilemap: TileMap, x_movement: float) -> None:
        """Handles horizontal movement and collision detection."""
        self.pos[0] += x_movement
        entity_rect = self.rect()

        for rect in tilemap.physical_rects_around(self.pos):
            if entity_rect.colliderect(rect):
                if x_movement > 0:  # Moving right
                    entity_rect.right = rect.left
                    self.collisions["right"] = True
                elif x_movement < 0:  # Moving left
                    entity_rect.left = rect.right
                    self.collisions["left"] = True
                self.pos[0] = float(entity_rect.x)
                break

    def _handle_y_collision(self, tilemap: TileMap, y_movement: float) -> None:
        """Handles vertical movement and collision detection."""
        self.pos[1] += y_movement
        entity_rect = self.rect()

        for rect in tilemap.physical_rects_around(self.pos):
            if entity_rect.colliderect(rect):
                if y_movement > 0:  # Moving down
                    entity_rect.bottom = rect.top
                    self.collisions["down"] = True
                elif y_movement < 0:  # Moving up
                    entity_rect.top = rect.bottom
                    self.collisions["up"] = True
                self.pos[1] = float(entity_rect.y)
                break

    def _apply_gravity(
        self, gravity: float = 0.1, terminal_velocity: float = 5.0
    ) -> None:
        """Applies gravity to the entity's vertical velocity."""
        self.velocity[1] = min(terminal_velocity, self.velocity[1] + gravity)
        if self.collisions["down"] or self.collisions["up"]:
            self.velocity[1] = 0.0


class Player(PhysicalEntity):
    """
    Represents the player character in the game.
    Inherits from PhysicalEntity to handle physics and collisions.
    """

    def __init__(
        self,
        pos: tuple[int, int],
        size: tuple[int, int],
        assets: dict[str, pygame.Surface],
    ) -> None:
        super().__init__("player", pos, size, assets)
        self.set_action("idle")
        self.air_time = 0

    def update(self, tilemap: TileMap, movement: tuple[int, int] = (0, 0)) -> None:
        """Updates the player's state for one frame."""
        super().update(tilemap, movement)
        if self.collisions["down"]:
            self.air_time = 0

        if self.air_time > 4:
            self.set_action("jump")
        elif movement[0] != 0:
            self.set_action("run")
        else:
            self.set_action("idle")
