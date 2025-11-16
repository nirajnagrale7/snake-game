# Snake Game

This is a simple Snake game implemented in Python using the Pygame library. The objective of the game is to control a snake to eat food and grow in length while avoiding collisions with the walls and itself.

## Project Structure

```
snake-game
├── src
│   ├── main.py          # Entry point of the game
│   ├── game.py          # Game logic and state management
│   ├── snake.py         # Snake class and movement logic
│   ├── food.py          # Food class for spawning food
│   └── config.py        # Configuration constants
├── tests
│   ├── test_game.py     # Unit tests for the Game class
│   └── test_snake.py    # Unit tests for the Snake class
├── requirements.txt      # Project dependencies
├── README.md             # Project documentation
└── .gitignore            # Git ignore file
```

## Requirements

To run this project, you need to have Python and Pygame installed. You can install the required dependencies by running:

```
pip install -r requirements.txt
```

## Running the Game

To start the game, run the following command:

```
python src/main.py
```

## Controls

- Use the arrow keys to control the direction of the snake.
- Eat the food to grow the snake.
- Avoid colliding with the walls or the snake's own body.

## License

This project is open source and available under the MIT License.