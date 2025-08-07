from pathlib import Path

import pygame

BASE_IMAGE_PATH = Path("data/images")


def load_image(path: str) -> pygame.Surface:
    img = pygame.image.load(BASE_IMAGE_PATH / path).convert()
    img.set_colorkey((0, 0, 0))
    return img


def load_images(path: str) -> dict[str, pygame.Surface]:
    folder = BASE_IMAGE_PATH / path
    images = {}
    for file in sorted(folder.glob("*.png")):
        # Use the relative path from BASE_IMAGE_PATH for load_image
        relative_path = file.relative_to(BASE_IMAGE_PATH)
        images[file.stem] = load_image(str(relative_path))
    return images
