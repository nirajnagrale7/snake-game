import pygame
import random
from config import SCREEN_WIDTH, SCREEN_HEIGHT, GRID_SIZE, FOOD_COLOR

class Food:
    def __init__(self):
        self.position = [random.randint(0, (SCREEN_WIDTH // GRID_SIZE) - 1) * GRID_SIZE,
                         random.randint(0, (SCREEN_HEIGHT // GRID_SIZE) - 1) * GRID_SIZE]

    def spawn(self):
        self.position = [random.randint(0, (SCREEN_WIDTH // GRID_SIZE) - 1) * GRID_SIZE,
                         random.randint(0, (SCREEN_HEIGHT // GRID_SIZE) - 1) * GRID_SIZE]

    def draw(self, screen):
        pygame.draw.rect(screen, FOOD_COLOR, 
                        (self.position[0], self.position[1], GRID_SIZE, GRID_SIZE))