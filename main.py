from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from scoremanager import ScoreManager

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    Player.containers = (updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)
    asteriod_field = AsteroidField()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    
     # Initialize pygame
    pygame.init()
    
    # Initialize Score
    score_manager = ScoreManager()
    
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    clock = pygame.time.Clock()
    dt = 0
    
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game Over")
                sys.exit()
            for shot in shots:
                if asteroid.collides_with(shot):
                    score_manager.add_points(asteroid.get_points())
                    log_event(f"asteroid_shot!, current score = {score_manager.get_score()}")
                    asteroid.split()
                    shot.kill()
                    
        for drawable_object in drawable:
            drawable_object.draw(screen)
            
        score_manager.draw(screen)
        
        pygame.display.flip()
        dt = clock.tick(60) /1000
        

if __name__ == "__main__":
    main()
