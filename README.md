# Pong

A classic Pong game developed in Python using the **Pygame** library. Two players compete locally, controlling their own paddles to bounce a ball and score points against their opponent.

## Features

- Local multiplayer for two players.
- Keyboard-controlled paddles.
- Collision detection between the ball, paddles and walls.
- Variable ball bounce angles depending on where the ball hits the paddle.
- Real-time score tracking.
- Sound effects generated directly in Python for collisions, wall bounces and scoring.
- Start, pause and end-game screens.
- The first player to reach **5 points** wins.

## Controls

| Player | Move Up | Move Down |
|:---:|:---:|:---:|
| Player 1 (left) | `Z` | `S` |
| Player 2 (right) | `I` | `K` |

**Other controls:**
- `SPACE`: Start the game, resume after a point or exit after a victory.
- `Close window`: Quit the game.

## Installation

### Requirements

- Python 3.x
- Pygame

### Install Pygame

Open a terminal and run:

```bash
pip install pygame
```

### Run the game

Download or clone the repository, then execute the Python file:

```bash
python main.py
```

## Technologies Used

- **Python**: Main programming language.
- **Pygame**: Window management, graphics, keyboard input and sound effects.
- **Math**: Angle and ball trajectory calculations.
- **Array**: Audio data generation.

## Game Settings

The following parameters can be modified directly in the source code:

| Parameter | Value | Description |
|---|---:|---|
| `WIDTH` | 800 | Window width |
| `HEIGHT` | 600 | Window height |
| `WIDTH_RECT` | 20 | Paddle width |
| `HEIGHT_RECT` | 150 | Paddle height |
| `RADIUS_CIRCLE` | 20 | Ball radius |
| `ANGLE_MAX_CIRCLE` | 60° | Maximum bounce angle |
| `POINTS_TO_WIN` | 5 | Points required to win |
| `vel` | 20 | Movement speed |

## Author

Personal project developed as part of my Python learning journey.