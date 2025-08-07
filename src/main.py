import sys

import pygame

from entities import PhysicalEntity
from utils import load_image


class Game:
    def __init__(self) -> None:
        pygame.init()
        self.screen = pygame.display.set_mode((800, 600))
        pygame.display.set_caption("Solz")
        self.clock = pygame.time.Clock()
        self.movement = [False, False]
        self.assets = {
            "player": load_image("entities/player.png"),
        }

        self.player = PhysicalEntity(self, "player", (50, 50), (8, 15))

    def run(self) -> None:
        while True:
            sky_blue = (135, 206, 235)
            self.screen.fill(sky_blue)
            self.player.update((self.movement[1] - self.movement[0], 0))
            self.player.render(self.screen)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_a:
                        self.movement[0] = True
                    elif event.key == pygame.K_d:
                        self.movement[1] = True
                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_a:
                        self.movement[0] = False
                    elif event.key == pygame.K_d:
                        self.movement[1] = False

            pygame.display.update()
            self.clock.tick(60)


def main() -> None:
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
