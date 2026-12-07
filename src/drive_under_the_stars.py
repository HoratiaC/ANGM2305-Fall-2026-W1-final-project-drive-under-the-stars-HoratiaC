import pygame
import turtle
import random


def main():
    pygame.init()
    pygame.display.set_caption("Drive Under the Stars")
    resolution = (800, 600)
    screen = pygame.display.set_mode(resolution)
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill('Dark Blue')
        surf = pygame.Surface((30, 40))
        screen.blit(surf)
        pygame.display.flip()
    pygame.quit()


if __name__ == "__main__":
    main()