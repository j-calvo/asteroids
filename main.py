from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, STARFIELD_TYPE, NUM_STARS, BACKGROUND_COLOR
from logger import log_state, log_event
from scoremanager import ScoreManager
from gamestate import GameState
from pausemenu import PauseMenu
from starfield import SimpleStarfield, Starfield, NebulaStarfield

def create_starfield():
    """Create the appropriate starfield based on settings"""
    if STARFIELD_TYPE == "simple":
        return SimpleStarfield(NUM_STARS)
    elif STARFIELD_TYPE == "nebula":
        return NebulaStarfield(NUM_STARS)
    else:  # "twinkling" or default
        return Starfield(NUM_STARS)

def reset_game_objects():
    """Reset all game objects for a new game"""
    # Clear all sprite groups
    for group in [updatable, drawable, asteroids, shots]:
        group.empty()
    
    # Create new game objects
    asteroid_field = AsteroidField()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    return asteroid_field, player

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    # Initialize pygame
    pygame.init()
    
    # Initialize game managers
    score_manager = ScoreManager()
    game_state = GameState()
    pause_menu = PauseMenu()
    starfield = create_starfield()  # Create starfield background
    
    # Initialize fonts
    game_state.initialize_fonts()
    pause_menu.initialize_fonts()
    
    # Initialize sprite groups
    global updatable, drawable, asteroids, shots
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    # Set up containers
    Asteroid.containers = (asteroids, updatable, drawable)
    Player.containers = (updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable)
    
    # Create initial game objects
    asteroid_field, player = reset_game_objects()
    
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Asteroids")
    clock = pygame.time.Clock()
    dt = 0
    
    while True:
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
            # Handle game over input
            if game_state.game_over:
                result = game_state.handle_game_over_input(event)
                if result == "restart":
                    # Reset everything for new game
                    score_manager.reset()
                    game_state.reset_game()
                    pause_menu.reset()
                    asteroid_field, player = reset_game_objects()
                elif result == "quit":
                    return
            
            # Handle pause menu input
            elif game_state.paused:
                result = pause_menu.handle_input(event)
                if result == "continue":
                    game_state.unpause_game()
                elif result == "quit":
                    return
            
            # Handle normal game input
            else:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        # Pause the game
                        game_state.pause_game()
        
        # Update starfield (always, even when paused for subtle animation)
        starfield.update(dt)
        
        # Skip game logic if game is over
        if game_state.game_over:
            screen.fill(BACKGROUND_COLOR)
            starfield.draw(screen)  # Draw starfield background
            # Draw remaining game objects
            for drawable_object in drawable:
                drawable_object.draw(screen)
            # Draw UI
            score_manager.draw(screen)
            game_state.draw_hud(screen)
            game_state.draw_game_over(screen, score_manager.get_score())
            pygame.display.flip()
            dt = clock.tick(60) / 1000
            continue
        
        # Handle pause state
        if game_state.paused:
            screen.fill(BACKGROUND_COLOR)
            starfield.draw(screen)  # Draw starfield background
            # Draw game objects (frozen)
            for drawable_object in drawable:
                drawable_object.draw(screen)
            # Draw UI
            score_manager.draw(screen)
            game_state.draw_hud(screen)
            # Draw pause menu
            pause_menu.draw(screen)
            pygame.display.flip()
            dt = clock.tick(60) / 1000
            continue
        
        # Normal game logic (only when not paused)
        log_state()
        screen.fill(BACKGROUND_COLOR)
        starfield.draw(screen)  # Draw starfield background
        updatable.update(dt)
        
        # Check collisions
        for asteroid in asteroids:
            # Player-asteroid collision (only if player is not invincible)
            if player.can_collide_with_asteroids() and player.collides_with(asteroid):
                log_event("player_hit", lives_remaining=game_state.lives - 1)
                
                # Player loses a life
                still_alive = game_state.lose_life()
                
                if still_alive:
                    # Player still has lives - make invincible and continue
                    player.make_invincible()
                    print(f"Player hit! Lives remaining: {game_state.lives}")
                else:
                    # Game over
                    print(f"Game Over! Final Score: {score_manager.get_score()}")
                    # Don't exit immediately - let the game over screen show
            
            # Shot-asteroid collision
            for shot in shots:
                if asteroid.collides_with(shot):
                    score_manager.add_points(asteroid.get_points())
                    log_event("asteroid_shot", score=score_manager.get_score())
                    asteroid.split()
                    shot.kill()
        
        # Draw everything
        for drawable_object in drawable:
            drawable_object.draw(screen)
        
        # Draw UI
        score_manager.draw(screen)
        game_state.draw_hud(screen)
        
        pygame.display.flip()
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()