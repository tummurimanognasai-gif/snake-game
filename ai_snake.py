import pygame
import random
from collections import namedtuple

pygame.init()

Point = namedtuple("Point", "x y")
BLOCK = 20
SPEED = 10

screen = pygame.display.set_mode((640, 480))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 25)

snake = [Point(320, 240), Point(300, 240), Point(280, 240)]
direction = "RIGHT"

def random_food():
    return Point(
        random.randrange(0, 640, BLOCK),
        random.randrange(0, 480, BLOCK)
    )

food = random_food()
score = 0
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                direction = "LEFT"
            elif event.key == pygame.K_RIGHT:
                direction = "RIGHT"
            elif event.key == pygame.K_UP:
                direction = "UP"
            elif event.key == pygame.K_DOWN:
                direction = "DOWN"

    head = snake[0]
    if direction == "RIGHT":
        head = Point(head.x + BLOCK, head.y)
    elif direction == "LEFT":
        head = Point(head.x - BLOCK, head.y)
    elif direction == "UP":
        head = Point(head.x, head.y - BLOCK)
    elif direction == "DOWN":
        head = Point(head.x, head.y + BLOCK)

    if (
        head.x < 0 or head.x >= 640 or
        head.y < 0 or head.y >= 480 or
        head in snake
    ):
        running = False

    snake.insert(0, head)

    if head == food:
        score += 1
        food = random_food()
    else:
        snake.pop()

    screen.fill((30, 30, 30))
    for s in snake:
        pygame.draw.rect(screen, (0, 255, 150), (s.x, s.y, BLOCK, BLOCK))
    pygame.draw.rect(screen, (255, 0, 100), (food.x, food.y, BLOCK, BLOCK))

    text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(text, (10, 10))
    pygame.display.flip()
    clock.tick(SPEED)

pygame.quit()
