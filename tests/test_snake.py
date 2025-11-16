import unittest
from src.snake import Snake

class TestSnake(unittest.TestCase):
    def setUp(self):
        self.snake = Snake()

    def test_initial_length(self):
        self.assertEqual(len(self.snake.body), 1)

    def test_move(self):
        initial_position = self.snake.body[0]
        self.snake.move('UP')
        self.assertNotEqual(initial_position, self.snake.body[0])

    def test_grow(self):
        initial_length = len(self.snake.body)
        self.snake.grow()
        self.assertEqual(len(self.snake.body), initial_length + 1)

    def test_collision_with_self(self):
        self.snake.move('UP')
        self.snake.move('UP')
        self.snake.move('DOWN')
        self.snake.move('DOWN')
        self.snake.move('LEFT')
        self.snake.move('LEFT')
        self.snake.move('RIGHT')
        self.snake.move('RIGHT')
        self.assertTrue(self.snake.check_collision_with_self())

if __name__ == '__main__':
    unittest.main()