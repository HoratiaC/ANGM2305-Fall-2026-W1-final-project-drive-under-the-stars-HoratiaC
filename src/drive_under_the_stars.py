import pygame


def main():
    pygame.init()
    pygame.display.set_caption("Drive Under the Stars")
    resolution = (800, 700)
    screen = pygame.display.set_mode(resolution)
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        screen.fill('Blue')
    pygame.quit()


if __name__ == "__main__":
    main()