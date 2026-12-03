import math
from dataclasses import dataclass
import pygame

WIDTH, HEIGHT = 1024, 600
MAX_BIRD_SPEED = 15
CRUISING_ALTITUDE = 550
SKY_COLOR = (135, 240, 255)

pygame.init()
pygame.font.init() 
pygame.mixer.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")
clock = pygame.time.Clock()

@dataclass
class Bird:
    x: int
    y: int
    state: str = "grounded"
    speed: int = MAX_BIRD_SPEED
    rotation: int = 0
    color: tuple = (100, 100, 100)

    def draw(self):
        base_coords = [
            (-56, 0), (-13, 2), (-15, 7), (-12, 7), (-8, 2), (-1, 2),
            (-6, 6), (-5, 6), (8, 2), (16, 2), (19, -2), (8, -2),
            (-5, -8), (-6, -8), (-1, -2), (-13, -2)]
        rotated = base_coords if self.rotation == 0 else [
            (x * math.cos(self.rotation) - y * math.sin(self.rotation),
             x * math.sin(self.rotation) + y * math.cos(self.rotation))
            for x, y in base_coords]
        coords = [(WIDTH//2 + 4*x, self.y - 4*y) for x, y in rotated]
        pygame.draw.polygon(screen, self.color, coords)

    def move(self):
        if self.state == "descending":
            self.y += self.speed * 0.1
        elif self.state == "rising":
            self.y -= self.speed * 0.1

bird = Bird(0, y=CRUISING_ALTITUDE)

def draw_scene():
    if bird.state == "grounded":
        screen.fill(SKY_COLOR)
        x = -bird.x
        bird.draw()
        bird.move()
    clock.tick(60)
    pygame.display.flip()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.display.quit()
            raise SystemExit
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP or pygame.K_w and bird.state == "grounded":
                bird.rotation = 0.2
                bird.y -= 30
    draw_scene()