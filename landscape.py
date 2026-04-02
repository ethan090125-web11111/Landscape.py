import pygame
import random

# Initialize Pygame
pygame.init()

# Screen settings
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Landscape")

# Colors
SKY_COLOR = (30, 50, 100)
GRASS_COLOR = (20, 120, 60)
HOUSE_COLOR = (255, 200, 50)
ROOF_COLOR = (180, 30, 20)
WINDOW_COLOR = (255, 255, 100)
DOOR_COLOR = (100, 60, 20)
TREE_TRUNK_COLOR = (100, 60, 20)
TREE_LEAF_COLOR = (30, 100, 40)
CLOUD_COLOR = (200, 200, 220)
MOON_COLOR = (255, 255, 200)

# Game variables
clock = pygame.time.Clock()
running = True
frame_count = 0

# Moon animation variables
moon_x = 100
moon_y = 100
moon_speed = 1

# Tree positions (loop to draw multiple trees)
tree_x_positions = [100, 200, 300, 500, 600, 700]
tree_base_y = 500

def draw_house(x, y):
    """Draw a compound shape: house (rectangle + triangle + small rectangles)"""
    # Main house body
    pygame.draw.rect(screen, HOUSE_COLOR, (x, y, 100, 100))
    # Roof (triangle)
    pygame.draw.polygon(screen, ROOF_COLOR, [(x, y), (x + 50, y - 50), (x + 100, y)])
    # Window
    pygame.draw.rect(screen, WINDOW_COLOR, (x + 20, y + 20, 25, 25))
    # Door
    pygame.draw.rect(screen, DOOR_COLOR, (x + 60, y + 50, 30, 50))
    # Doorknob
    pygame.draw.circle(screen, (255, 215, 0), (x + 80, y + 75), 3)

def draw_tree(x, y):
    """Draw a compound shape: tree (rectangle trunk + circle leaves)"""
    # Trunk
    pygame.draw.rect(screen, TREE_TRUNK_COLOR, (x, y, 20, 50))
    # Leaves (3 overlapping circles)
    pygame.draw.circle(screen, TREE_LEAF_COLOR, (x + 10, y - 20), 30)
    pygame.draw.circle(screen, TREE_LEAF_COLOR, (x - 15, y - 10), 25)
    pygame.draw.circle(screen, TREE_LEAF_COLOR, (x + 35, y - 10), 25)

def draw_cloud(x, y):
    """Draw a compound shape: cloud (multiple circles)"""
    pygame.draw.circle(screen, CLOUD_COLOR, (x, y), 20)
    pygame.draw.circle(screen, CLOUD_COLOR, (x + 20, y), 25)
    pygame.draw.circle(screen, CLOUD_COLOR, (x + 40, y), 20)
    pygame.draw.circle(screen, CLOUD_COLOR, (x + 10, y - 10), 15)
    pygame.draw.circle(screen, CLOUD_COLOR, (x + 30, y - 10), 15)

# Main game loop
while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Fill background
    screen.fill(SKY_COLOR)

    # Draw grass (ground)
    pygame.draw.rect(screen, GRASS_COLOR, (0, SCREEN_HEIGHT - 100, SCREEN_WIDTH, 100))

    # Draw picket fence (loop to draw multiple pickets)
    fence_y = SCREEN_HEIGHT - 100
    for x in range(0, SCREEN_WIDTH, 30):
        pygame.draw.rect(screen, (200, 180, 140), (x, fence_y, 5, 30))

    # Draw row of trees (loop to draw multiple trees)
    for x in tree_x_positions:
        draw_tree(x, tree_base_y)

    # Draw house (compound shape)
    draw_house(350, 400)

    # Draw clouds
    draw_cloud(150, 80)
    draw_cloud(600, 100)

    # Draw moon (animated position)
    pygame.draw.circle(screen, MOON_COLOR, (moon_x, moon_y), 20)
    moon_x += moon_speed

    # If statement 1: Moon bounces at screen edges
    if moon_x > SCREEN_WIDTH - 20 or moon_x < 20:
        moon_speed *= -1

    # If statement 2: Change sky color gradually every 100 frames
    frame_count += 1
    if frame_count % 100 == 0:
        r, g, b = SKY_COLOR
        SKY_COLOR = (r, g, min(b + 5, 150))  # Gradually lighten blue

    # Update display
    pygame.display.flip()
    clock.tick(60)

pygame.quit()