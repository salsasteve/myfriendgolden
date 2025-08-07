from pathlib import Path

import pygame

BASE_IMAGE_PATH = "data/images/"


def load_image(path: str) -> pygame.Surface:
    full_path = Path(BASE_IMAGE_PATH) / path
    img = pygame.image.load(full_path).convert()
    img.set_colorkey((0, 0, 0))
    return img
