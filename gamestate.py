import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_LIVES

class GameState:
    def __init__(self):
        self.lives = PLAYER_LIVES
        self.game_over = False
        self.paused = False
        self.font_large = None
        self.font_medium = None
        self.font_small = None
        
    def initialize_fonts(self):
        """Initialize fonts after pygame.init() is called"""
        self.font_large = pygame.font.Font(None, 72)
        self.font_medium = pygame.font.Font(None, 48)
        self.font_small = pygame.font.Font(None, 36)
    
    def lose_life(self):
        """Player loses a life"""
        self.lives -= 1
        if self.lives <= 0:
            self.game_over = True
        return self.lives > 0  # Return True if player still has lives
    
    def toggle_pause(self):
        """Toggle pause state"""
        self.paused = not self.paused
    
    def pause_game(self):
        """Pause the game"""
        self.paused = True
    
    def unpause_game(self):
        """Unpause the game"""
        self.paused = False
    
    def reset_game(self):
        """Reset game state for new game"""
        self.lives = PLAYER_LIVES
        self.game_over = False
        self.paused = False
    
    def draw_hud(self, screen):
        """Draw the HUD (lives display)"""
        if not self.font_small:
            return
            
        # Draw lives (top left)
        lives_text = self.font_small.render(f"Lives: {self.lives}", True, "white")
        screen.blit(lives_text, (10, 10))
    
    def draw_game_over(self, screen, final_score):
        """Draw game over screen with score"""
        if not self.game_over or not self.font_large or not self.font_medium:
            return
        
        # Semi-transparent overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill("black")
        screen.blit(overlay, (0, 0))
        
        # Game Over text (centered)
        game_over_text = self.font_large.render("GAME OVER", True, "red")
        game_over_rect = game_over_text.get_rect()
        game_over_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50)
        screen.blit(game_over_text, game_over_rect)
        
        # Final Score text (centered, below game over)
        final_score_text = self.font_medium.render(f"Score: {final_score}", True, "white")
        final_score_rect = final_score_text.get_rect()
        final_score_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20)
        screen.blit(final_score_text, final_score_rect)
        
        # Restart instruction
        restart_text = self.font_small.render("Press R to restart or ESC to quit", True, "gray")
        restart_rect = restart_text.get_rect()
        restart_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 80)
        screen.blit(restart_text, restart_rect)
    
    def handle_game_over_input(self, event):
        """Handle input during game over screen"""
        if not self.game_over:
            return False
            
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                # Restart game
                return "restart"
            elif event.key == pygame.K_ESCAPE:
                # Quit game
                return "quit"
        return False