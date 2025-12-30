# Snake AI with Q-Learning

A Snake game implementation using reinforcement learning (Q-learning) to train an AI agent to play the game.

## Overview

This project implements a classic Snake game where an AI agent learns to play using Q-learning, a model-free reinforcement learning algorithm. The agent learns to navigate a grid, eat apples, and avoid hitting walls or its own body.

### Features

- **Q-Learning Algorithm**: The agent uses a Q-table to learn optimal moves based on its environment
- **Radar System**: The agent perceives its surroundings through a 9-cell radar that detects walls, body parts, and apples
- **Trainable AI**: Train the agent over thousands of iterations to improve performance
- **Save/Load Q-tables**: Save trained Q-tables and load them for later use

## Requirements

- Python 3.x

## How to Run (No Graphics Version)

1. Navigate to the project directory:
   ```bash
   cd /path/to/Snake
   ```

2. Run the no-graphic version:
   ```bash
   python no-graphic.py
   ```

3. You will be prompted to:
   - Enter a Q-table filename to load (press Enter to start fresh)
   - Choose play mode (`y` for play mode, `n` for training mode)

4. The program will run 10,000 iterations by default. After completion:
   - The final grid state will be displayed
   - Scores will be shown
   - You can press Enter to run again or type anything else to quit

## Configuration

The following parameters can be adjusted in `logic.py`:

| Parameter | Default | Description |
|-----------|---------|-------------|
| `GRID_SIZE` | 7 | Size of the game grid |
| `LEARNING_RATE` | 0.8 | Q-learning learning rate |
| `DISCOUNT_FACTOR` | 0.8 | Q-learning discount factor |
| `NOISE` | 1 | Initial exploration rate (epsilon) |

## Project Structure

```
Snake/
├── logic.py        # Core game and Q-learning logic
├── no-graphic.py   # Text-based runner for training/playing
├── qtables/        # Saved Q-table files
├── saved/          # Additional saved data
├── graphs/         # Output graphs (if enabled)
└── README.md       # This file
```

## How It Works

1. **Environment**: A 7x7 grid where the snake moves and apples spawn randomly
2. **State**: The agent observes an 8-cell radar around its head, detecting walls (`W`), body parts (`X`), apples (`A`), or empty space
3. **Actions**: The agent can move UP, DOWN, LEFT, or RIGHT
4. **Rewards**:
   - `+100` for eating an apple
   - `-10` for hitting a wall or itself
   - `-2` for each move (encourages efficiency)

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

