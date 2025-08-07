from pathlib import Path

import pygame

BASE_IMAGE_PATH = Path("data/images")


def load_image(path: str) -> pygame.Surface:
    img = pygame.image.load(BASE_IMAGE_PATH / path).convert()
    img.set_colorkey((0, 0, 0))
    return img


def load_images(path: str) -> dict[str, pygame.Surface]:
    folder = BASE_IMAGE_PATH / path
    return {
        file.stem: pygame.image.load(file).convert_alpha()
        for file in sorted(folder.glob("*.png"))
    }
