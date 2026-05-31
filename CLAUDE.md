# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the project

```bash
# Activate the virtual environment first
source .venv/bin/activate

# Run the training/play loop (prompts for qtable file and mode)
python no-graphic.py
```

At the prompt, enter a qtable filename from `qtables/` to load a saved model, or press Enter to start fresh. Enter `y` for play mode (no Q-table updates) or `n` for training mode.

## Architecture

All game and learning logic lives in `logic.py`. `no-graphic.py` is a thin text-based runner that subclasses `GameLogic`.

### Class hierarchy in `logic.py`

- **`GameLogic`** — top-level orchestrator. Owns an `EnvironmentLogic` instance, tracks scores across episodes, calls `setup()` to initialize, and `end_game()` to save the Q-table.
- **`EnvironmentLogic`** — the grid and physics. Maintains the 2D grid, places apples, computes the radar state, applies moves, and returns rewards. Owns an `AgentLogic` instance.
- **`AgentLogic`** — the RL agent. Holds the snake's head/body positions, selects actions (epsilon-greedy), calls `env.do()`, handles win/death transitions, and delegates Q-table updates to `QTableLogic`.
- **`QTableLogic`** — the Q-table. Maps `(radar_tuple) → {action: Q-value}`. Saves/loads via `pickle` into `qtables/`.

### State representation

The agent's state is a 9-tuple radar (`RADAR_SIZE = 9`) of the 8 cells surrounding the snake's head — index 4 (center) is always `None` and unused. Each cell is one of `'W'` (wall), `'X'` (body), `'A'` (apple), or `None` (empty). When the apple is not in the immediate 8-cell neighbourhood, its direction is injected into the radar via `sign()` so the agent always has a bearing on it.

### Reward structure

| Event | Reward |
|-------|--------|
| Eat apple | +100 |
| Hit wall or self | −10 |
| Any other move | −2 |

### Q-table persistence

Q-tables are pickled to `qtables/<prefix>l_<lr>_d_<df>.qtable`. Pass the full path (including `qtables/`) when loading. The `saved/` directory holds additional copies.

## Known issue

`no-graphic.py` line 22 assigns to `set_play_mode` rather than calling it:
```python
self.env.agent.set_play_mode = play_mode   # bug: overwrites the method
```
It should be:
```python
self.env.agent.set_play_mode(play_mode)
```
This means `play_mode` is currently always `False` (the `AgentLogic` default) regardless of user input.

## Key parameters (top of `logic.py`)

| Constant | Default | Effect |
|----------|---------|--------|
| `GRID_SIZE` | 7 | Grid dimensions |
| `LEARNING_RATE` | 0.8 | Q-learning α |
| `DISCOUNT_FACTOR` | 0.8 | Q-learning γ |
| `NOISE` | 1 | Initial epsilon; decays ×0.9999 per random action |
