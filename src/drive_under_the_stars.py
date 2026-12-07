import pygame
import turtle
import random





def main():
    pygame.init()
    pygame.display.set_caption("Drive Under the Stars")
    resolution = (800, 600)
    screen = pygame.display.set_mode(resolution)
    screen.fill('Dark Blue')

    for _ in range(100):
        x = random.randint(0, 800)
        y = random.randint(0, 600)
        pygame.draw.circle(screen, (128, 0, 148), (x, y), 2)
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        pygame.display.flip()
    pygame.quit()


if __name__ == "__main__":
    main()

    