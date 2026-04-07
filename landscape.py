import pygame
import math

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

SKY_BLUE = [135, 206, 235]
GRASS_GREEN = (0, 255, 0)
SUN_COLOR = [255, 255, 0]
WOOD_BROWN = (139, 69, 19)
LEAF_GREEN = (0, 200, 0)

cloud_x = 700        
sun_radius = 40      
frame_count = 0      

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    frame_count += 1
    
    cloud_x += 2
    if cloud_x > WIDTH: 
        cloud_x = -150

    if SUN_COLOR[1] > 100:
        SUN_COLOR[1] -= 2  
    
    if frame_count % 200 < 100:
        sun_radius += 0.1
    else:
        sun_radius -= 0.1

    screen.fill(SKY_BLUE)

    MOUNTAIN_GRAY = (100, 100, 100)
    SNOW_WHITE = (255, 255, 255)

    mountain_points = [(100, 400), (200, 300), (300, 350), (400, 150), (700, 400)]
    pygame.draw.polygon(screen, MOUNTAIN_GRAY, mountain_points)

    snow_points = [(377, 192), (400, 150), (450, 192)]
    pygame.draw.polygon(screen, SNOW_WHITE, snow_points)

    pygame.draw.circle(screen, SUN_COLOR, (700, 80), int(sun_radius))

    pygame.draw.circle(screen, (255, 255, 255), (cloud_x, 100), 30)
    pygame.draw.circle(screen, (255, 255, 255), (cloud_x + 40, 100), 40)
    pygame.draw.circle(screen, (255, 255, 255), (cloud_x + 80, 100), 30)

    pygame.draw.rect(screen, GRASS_GREEN, (0, 400, WIDTH, 200))

    for i in range(5):
        tree_x = 100 + i * 150
        pygame.draw.rect(screen, WOOD_BROWN, (tree_x, 350, 30, 60))
        pygame.draw.circle(screen, LEAF_GREEN, (tree_x + 15, 330), 40)

    for x in range(0, WIDTH, 40):
        pygame.draw.rect(screen, (210, 180, 140), (x, 420, 20, 50))
        pygame.draw.polygon(screen, (210, 180, 140), [(x, 420), (x + 20, 420), (x + 10, 400)])
        pygame.draw.rect(screen, (210, 180, 140), (0, 430, 800, 16))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
