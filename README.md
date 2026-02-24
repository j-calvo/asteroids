# 🚀 Asteroids Game

A modern recreation of the classic Asteroids arcade game built with Python and Pygame. Navigate through space, destroy asteroids, and survive as long as possible in this enhanced version of the timeless space shooter.

![Python](https://img.shields.io/badge/python-v3.13+-blue.svg)
![Pygame](https://img.shields.io/badge/pygame-v2.6.1-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## 🎮 Game Features

### Core Gameplay
- **Classic Asteroids Action**: Navigate a triangular spaceship through an asteroid field
- **Precise Triangle Collision**: Advanced collision detection that matches the ship's visual shape
- **Dynamic Asteroid Splitting**: Large asteroids break into smaller pieces when shot
- **Lives System**: Start with 3 lives and invincibility frames after taking damage
- **Progressive Scoring**: Different asteroid sizes award different point values

### Enhanced Features
- **Starfield Background**: Beautiful procedurally generated space backdrop with twinkling stars
- **Invincibility Frames**: 2-second blinking effect after taking damage
- **Pause System**: Full pause menu with continue/quit options
- **Game Over Screen**: Displays final score with restart functionality
- **Comprehensive Logging**: Detailed game state tracking for analysis

### Visual & Audio
- **Multiple Control Schemes**: Support for both WASD and Arrow key controls
- **Smooth Animations**: 60 FPS gameplay with delta-time movement
- **Responsive UI**: Clean HUD showing lives and score
- **Space Atmosphere**: Customizable starfield with multiple visual styles

## 🎯 Game Mechanics

### Controls
| Action | WASD | Arrow Keys | Alternative |
|--------|------|------------|-------------|
| Rotate Left | A | ← | |
| Rotate Right | D | → | |
| Thrust Forward | W | ↑ | |
| Thrust Backward | S | ↓ | |
| Shoot | Space | Space | |
| Pause | ESC | ESC | |

### Gameplay Rules
1. **Objective**: Destroy asteroids to earn points and survive
2. **Lives**: Start with 3 lives, lose one per asteroid collision
3. **Invincibility**: 2-second immunity after taking damage (ship blinks)
4. **Scoring**: 
   - Large asteroids: More points
   - Medium asteroids: Medium points  
   - Small asteroids: Base points
5. **Asteroid Behavior**: 
   - Spawn from screen edges at regular intervals
   - Split into 2 smaller asteroids when shot (except smallest size)
   - Move in straight lines with random velocities

### Game States
- **Playing**: Normal gameplay with full controls
- **Paused**: Game frozen, pause menu active (ESC to toggle)
- **Game Over**: Display final score, restart with R or quit with ESC

## 🛠️ Development Setup

### Prerequisites
- Python 3.13 or higher
- pip (Python package installer)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Asteroids
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv asteroids-env
   
   # On Windows
   asteroids-env\Scripts\activate
   
   # On macOS/Linux
   source asteroids-env/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install pygame==2.6.1
   ```
   
   Or using the project file:
   ```bash
   pip install -e .
   ```

4. **Run the game**
   ```bash
   python main.py
   ```

### Development Dependencies
The game uses the following key dependencies:
- **Pygame 2.6.1**: Game engine and graphics
- **Python 3.13+**: Core language features

### Project Structure
```
Asteroids/
├── main.py              # Main game loop and initialization
├── player.py            # Player ship class with triangle collision
├── asteroid.py          # Asteroid objects and splitting logic
├── asteroidfield.py     # Asteroid spawning system
├── shot.py              # Projectile objects
├── circleshape.py       # Base class for circular game objects
├── collision_utils.py   # Advanced collision detection algorithms
├── scoremanager.py      # Score tracking and display
├── gamestate.py         # Game state management (lives, game over)
├── pausemenu.py         # Pause menu system
├── starfield.py         # Background starfield generation
├── logger.py            # Game state and event logging
├── constants.py         # Game configuration and constants
├── pyproject.toml       # Project configuration
└── README.md           # This file
```

## ⚙️ Configuration

### Game Settings
Customize the game by modifying `constants.py`:

```python
# Screen settings
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720

# Gameplay settings
PLAYER_LIVES = 3
INVINCIBILITY_DURATION = 2.0
ASTEROID_SPAWN_RATE_SECONDS = 0.8

# Starfield settings
STARFIELD_TYPE = "simple"  # Options: "simple", "twinkling", "nebula"
NUM_STARS = 200
BACKGROUND_COLOR = (5, 5, 15)
```

### Starfield Options
- **"simple"**: Static stars, best performance
- **"twinkling"**: Animated stars with subtle brightness changes
- **"nebula"**: Twinkling stars with subtle nebula clouds

## 🎮 Gameplay Tips

1. **Master the Physics**: The ship maintains momentum - use thrust wisely
2. **Strategic Positioning**: Stay mobile to avoid getting cornered by asteroids
3. **Timing is Key**: Use invincibility frames effectively after taking damage
4. **Target Priority**: Focus on larger asteroids first for more points
5. **Screen Awareness**: Asteroids spawn from all edges - watch your surroundings

## 🐛 Troubleshooting

### Common Issues

**Game won't start**
- Ensure Python 3.13+ is installed: `python --version`
- Verify Pygame installation: `pip show pygame`
- Check all required files are present

**Performance Issues**
- Try changing `STARFIELD_TYPE` to "simple" in `constants.py`
- Reduce `NUM_STARS` value
- Ensure no other resource-intensive applications are running

**Controls Not Responding**
- Make sure the game window has focus
- Try both WASD and arrow key controls
- Check if the game is paused (ESC to unpause)

## 🚀 Future Enhancements

Potential features for future development:
- [ ] Power-ups and special weapons
- [ ] Multiple ship types
- [ ] High score persistence
- [ ] Sound effects and music
- [ ] Particle effects for explosions
- [ ] Multiple difficulty levels
- [ ] Multiplayer support

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

## 🎯 Acknowledgments

- Inspired by the original Asteroids arcade game by Atari (1979)
- Built with Python and Pygame
- Developed as part of the Boot.dev curriculum

---

**Enjoy the game and happy asteroid hunting! 🚀**