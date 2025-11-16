import pygame
from snake import Snake
from food import Food
from config import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, BLACK, WHITE

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.game_over = False

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.game_over = True
            elif event.type == pygame.KEYDOWN:
                self.snake.change_direction(event.key)

    def update_game_state(self):
        self.snake.move()
        
        # Check if snake eats food
        if self.snake.head == self.food.position:
            self.score += 10
            self.snake.grow()
            self.food.spawn()

    def check_collisions(self):
        if self.snake.check_collision():
            self.game_over = True

    def render(self):
        self.screen.fill(BLACK)
        self.snake.draw(self.screen)
        self.food.draw(self.screen)
        self.draw_score()
        pygame.display.flip()

    def draw_score(self):
        font = pygame.font.Font(None, 36)
        score_text = font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))

    def run(self):
        while not self.game_over:
            self.handle_events()
            self.update_game_state()
            self.check_collisions()
            self.render()
            self.clock.tick(FPS)
        
        pygame.quit()

    def end_game(self):
        self.game_over = True