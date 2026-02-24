SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
PLAYER_RADIUS = 20
LINE_WIDTH = 2
PLAYER_TURN_SPEED = 300
PLAYER_SPEED = 200

ASTEROID_MIN_RADIUS = 20
ASTEROID_KINDS = 3
ASTEROID_SPAWN_RATE_SECONDS = 0.8
ASTEROID_MAX_RADIUS = ASTEROID_MIN_RADIUS * ASTEROID_KINDS

SHOT_RADIUS = 5
PLAYER_SHOT_SPEED = 500
PLAYER_SHOOT_COOLDOWN_SECONDS = 0.3

# Lives system constants
PLAYER_LIVES = 3
INVINCIBILITY_DURATION = 2.0  # 2 seconds of invincibility
BLINK_FREQUENCY = 0.1  # Blink every 0.1 seconds during invincibility

# Player initial direction
PLAYER_INITIAL_ROTATION = 180  # Point upward

# Pause menu constants
PAUSE_MENU_OPTIONS = ["CONTINUE", "QUIT"]

# Starfield settings
STARFIELD_TYPE = "nebula"  # Options: "simple", "twinkling", "nebula"
NUM_STARS = 200
BACKGROUND_COLOR = (5, 5, 15)  # Very dark blue instead of pure black