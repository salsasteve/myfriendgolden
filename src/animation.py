import pygame


class Animation:
    def __init__(
        self,
        images_dict: dict[str, pygame.Surface],
        image_duration: int = 5,
        loop: bool = True,
    ):
        self.images = list(images_dict.values())
        self.images_dict = images_dict
        self.image_duration = image_duration
        self.loop = loop
        self.done = False
        self.frame = 0

    def copy(self) -> "Animation":
        """Creates a copy of the animation with the same properties."""
        return Animation(self.images_dict, self.image_duration, self.loop)

    def image(self) -> pygame.Surface:
        """Returns the current image based on the frame and image duration."""
        return self.images[int(self.frame / self.image_duration)]

    def update(self) -> None:
        if self.loop:
            self.frame = (self.frame + 1) % (len(self.images) * self.image_duration)
        else:
            self.frame = min(self.frame + 1, len(self.images) * self.image_duration - 1)
            if self.frame >= len(self.images) * self.image_duration - 1:
                self.done = True
