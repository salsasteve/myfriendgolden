from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import pygame

    from main import Game


class PhysicalEntity:
    def __init__(
        self, game: "Game", e_type: str, pos: tuple[int, int], size: tuple[int, int]
    ) -> None:
        self.game = game
        self.type = e_type
        self.pos = list(pos)
        self.size = size
        self.velocity = [0, 0]

    def update(self, movement: tuple[int, int]) -> None:
        frame_movement = (
            movement[0] + self.velocity[0],
            movement[1] + self.velocity[1],
        )
        self.pos[0] += frame_movement[0]
        self.pos[1] += frame_movement[1]

    def render(self, surf: "pygame.Surface") -> None:
        surf.blit(self.game.assets["player"], self.pos)
