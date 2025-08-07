import sys

import pygame


class Game:
    def __init__(self)-> None:
        pygame.init()
        self.screen = pygame.display.set_mode((800, 600))
        pygame.display.set_caption("Solz")
        self.clock = pygame.time.Clock()
    def run(self)-> None:
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
            pygame.display.update()
            self.clock.tick(60)

def main() -> None:
    game = Game()
    game.run()

if __name__ == "__main__":
    main()
