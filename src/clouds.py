import random

import pygame


class Cloud:
    def __init__(
        self,
        pos: tuple[float, float],
        image_dict: dict[str, pygame.Surface],
        speed: float,
        depth: float,
    ) -> None:
        self.x, self.y = pos
        self.image = random.choice(list(image_dict.values()))
        self.speed = speed
        self.depth = depth

    def update(self) -> None:
        self.x += self.speed

    def render(self, surface: pygame.Surface, offset: tuple[int, int] = (0, 0)) -> None:
        render_pos = (self.x - offset[0] * self.depth, self.y - offset[1] * self.depth)
        x_offset = (
            render_pos[0] % (surface.get_width() + self.image.get_width())
            - self.image.get_width()
        )
        y_offset = (
            render_pos[1] % (surface.get_height() + self.image.get_height())
            - self.image.get_height()
        )

        surface.blit(self.image, (x_offset, y_offset))


class Clouds:
    def __init__(self, image_dict: dict[str, pygame.Surface], count: int = 16) -> None:
        self.clouds: list[Cloud] = []

        for _ in range(count):
            self.clouds.append(
                Cloud(
                    pos=(random.uniform(0, 800), random.uniform(0, 600)),
                    image_dict=image_dict,
                    speed=random.uniform(0.1, 0.5),
                    depth=random.uniform(0.6, 1.5),
                )
            )

        self.clouds.sort(key=lambda c: c.depth)

    def update(self) -> None:
        for cloud in self.clouds:
            cloud.update()

    def render(self, surf: pygame.Surface, offset: tuple[int, int] = (0, 0)) -> None:
        for cloud in self.clouds:
            cloud.render(surf, offset=offset)
