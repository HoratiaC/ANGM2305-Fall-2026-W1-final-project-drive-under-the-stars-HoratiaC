import pygame
import turtle
import random


"""
#Colors:
Dark Blue = (5, 5, 35)
White = (255, 255, 255)
Yellow = (255, 240, 150)
Red = (220, 20, 40)
Road_Color = (40, 40, 45)
Window_Color = (100, 200, 230)

#Car Variables:
car_x = 365
car_y = 450

car_width = 70
car_height = 120
car_speed = 6

#Background Variables:
road_line_y = 0

stars = []

for i in range(100):
    x = random.radint(0, 800)
    y = random.randint(0, 600)
    size = random.randint(1, 3)

    stars.append([x, y, size])

"""


def main():
    pygame.init()
    pygame.display.set_caption("Drive Under the Stars")
    screen = pygame.display.set_mode((800, 600))
    clock = pygame.time.Clock()

    
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        pygame.display.flip()
    pygame.quit()


if __name__ == "__main__":
    main()


def draw_sky():

    screen.fill('Dark Blue')

    for star in stars:
        pygame.draw.circle(screen, 'White', (star[0], star[1]), star[2])
        star[1] += 1

        if star[1] > HEIGHT:
            star[1] = 0
            star[0] = random.randint(0, WIDTH)

        pygame.draw.circle(screen, 'Yellow', (650, 100), 45)
        pygame.draw.circle(screen, 'Dark Blue', (670, 80), 40)