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


stars = []

for i in range(100):
    x = random.randint(0, 800)
    y = random.randint(0, 600)
    size = random.randint(1, 3)

    stars.append([x, y, size])

car_x = 365
car_y = 450

car_width = 70
car_height = 120
car_speed = 6



def draw_sky():

    DARK_BLUE = (5, 5, 35)
    YELLOW = (255, 240, 150)
    WHITE = (255, 255, 255)

    screen.fill(DARK_BLUE)

    for star in stars:
        pygame.draw.circle(screen, WHITE, (star[0], star[1]), star[2])
        star[1] += 1

        if star[1] > 600:
            star[1] = 0
            star[0] = random.randint(0, 800)

        pygame.draw.circle(screen, YELLOW, (650, 100), 45)
        pygame.draw.circle(screen, DARK_BLUE, (670, 80), 40)


def draw_road():

    ROAD_COLOR = (40, 40, 45)
    WHITE = (255, 255, 255)

    global road_line_y

    # Road
    pygame.draw.rect(screen, ROAD_COLOR, (200, 0, 400, 600))

    # Road Borders
    pygame.draw.line(screen, WHITE, (200, 0), (200, 600), 5)
    pygame.draw.line(screen, WHITE, (600, 0), (600, 600), 5)

    # Moving road markings
    for y in range(-50, 600, 100):
        pygame.draw.rect(screen, WHITE, (395, (y + road_line_y) % 600, 10, 50))

        road_line_y += 5


def draw_car(x,y):

    RED = (220, 20, 40)
    WINDOW_COLOR = (100, 200, 230)
    YELLOW = (255, 240, 150)

    car_width = 70
    car_height = 120

    # Car Body
    pygame.draw.rect(screen, RED, (x, y, car_width, car_height), border_radius=12)

    # Windows
    pygame.draw.rect(screen, WINDOW_COLOR, (x + 12, y + 15, 46, 30), border_radius=5)
    pygame.draw.rect(screen, WINDOW_COLOR, (x + 12, y + 65, 46, 25), border_radius=5)

    # Headlights
    pygame.draw.circle(screen, YELLOW, (x + 12, y + 5), 6)
    pygame.draw.circle(screen, YELLOW, (x + 58, y + 5), 6)

    # Wheels
    pygame.draw.rect(screen, (10, 10, 10), (x - 7, y + 20, 10, 25))
    pygame.draw.rect(screen, (10, 10, 10), (x + 67, y + 20, 10, 25))
    pygame.draw.rect(screen, (10, 10, 10), (x - 7, y + 85, 10, 25))
    pygame.draw.rect(screen, (10, 10, 10), (x + 67, y + 85, 10, 25))


def move_car():

    global car_x

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        car_x -= car_speed

    if keys[pygame.K_RIGHT]:
        car_x += car_speed

    # Keep car inside screen
    car_x = max(207, min(523, car_x))


