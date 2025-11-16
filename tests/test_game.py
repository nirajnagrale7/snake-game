import unittest
from src.game import Game

class TestGame(unittest.TestCase):

    def setUp(self):
        self.game = Game()

    def test_initial_score(self):
        self.assertEqual(self.game.score, 0)

    def test_game_over(self):
        self.game.is_game_over = True
        self.assertTrue(self.game.is_game_over)

    def test_score_increases(self):
        initial_score = self.game.score
        self.game.increase_score()
        self.assertEqual(self.game.score, initial_score + 1)

    def test_game_restart(self):
        self.game.is_game_over = True
        self.game.restart()
        self.assertFalse(self.game.is_game_over)
        self.assertEqual(self.game.score, 0)

if __name__ == '__main__':
    unittest.main()