import pygame
from config import SCREEN_WIDTH, SCREEN_HEIGHT, GRID_SIZE, SNAKE_COLOR, INITIAL_SNAKE_LENGTH

class Snake:
    def __init__(self):
        self.body = [[SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2] for _ in range(INITIAL_SNAKE_LENGTH)]
        self.direction = [GRID_SIZE, 0]  # Moving right by default
        self.next_direction = self.direction

    @property
    def head(self):
        return self.body[0]

    def change_direction(self, key):
        if key == pygame.K_UP and self.direction[1] == 0:
            self.next_direction = [0, -GRID_SIZE]
        elif key == pygame.K_DOWN and self.direction[1] == 0:
            self.next_direction = [0, GRID_SIZE]
        elif key == pygame.K_LEFT and self.direction[0] == 0:
            self.next_direction = [-GRID_SIZE, 0]
        elif key == pygame.K_RIGHT and self.direction[0] == 0:
            self.next_direction = [GRID_SIZE, 0]

    def move(self):
        self.direction = self.next_direction
        new_head = [self.head[0] + self.direction[0], self.head[1] + self.direction[1]]
        self.body.insert(0, new_head)
        self.body.pop()

    def grow(self):
        self.body.append(self.body[-1])

    def check_collision(self):
        # Check wall collision
        if (self.head[0] < 0 or self.head[0] >= SCREEN_WIDTH or 
            self.head[1] < 0 or self.head[1] >= SCREEN_HEIGHT):
            return True
        
        # Check self collision
        if self.head in self.body[1:]:
            return True
        
        return False

    def draw(self, screen):
        for segment in self.body:
            pygame.draw.rect(screen, SNAKE_COLOR, 
                           (segment[0], segment[1], GRID_SIZE, GRID_SIZE))