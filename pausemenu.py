import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PAUSE_MENU_OPTIONS

class PauseMenu:
    def __init__(self):
        self.selected_option = 0  # Index of currently selected option
        self.font_large = None
        self.font_medium = None
        self.font_small = None
        
    def initialize_fonts(self):
        """Initialize fonts after pygame.init() is called"""
        self.font_large = pygame.font.Font(None, 72)
        self.font_medium = pygame.font.Font(None, 48)
        self.font_small = pygame.font.Font(None, 36)
    
    def handle_input(self, event):
        """Handle input for the pause menu"""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP or event.key == pygame.K_w:
                # Move selection up
                self.selected_option = (self.selected_option - 1) % len(PAUSE_MENU_OPTIONS)
                return "navigate"
            elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                # Move selection down
                self.selected_option = (self.selected_option + 1) % len(PAUSE_MENU_OPTIONS)
                return "navigate"
            elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                # Select current option
                selected = PAUSE_MENU_OPTIONS[self.selected_option]
                if selected == "CONTINUE":
                    return "continue"
                elif selected == "QUIT":
                    return "quit"
            elif event.key == pygame.K_ESCAPE:
                # ESC also continues the game
                return "continue"
        return None
    
    def draw(self, screen):
        """Draw the pause menu"""
        if not self.font_large or not self.font_medium:
            return
        
        # Semi-transparent overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill("black")
        screen.blit(overlay, (0, 0))
        
        # Pause title
        pause_text = self.font_large.render("PAUSED", True, "white")
        pause_rect = pause_text.get_rect()
        pause_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100)
        screen.blit(pause_text, pause_rect)
        
        # Menu options
        for i, option in enumerate(PAUSE_MENU_OPTIONS):
            # Determine color based on selection
            if i == self.selected_option:
                color = "yellow"  # Highlighted option
                prefix = "> "
            else:
                color = "white"
                prefix = "  "
            
            # Render option text
            option_text = self.font_medium.render(f"{prefix}{option}", True, color)
            option_rect = option_text.get_rect()
            option_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + (i * 60))
            screen.blit(option_text, option_rect)
        
        # Instructions
        instruction_text = self.font_small.render("Use W/S or Arrow Keys to navigate, Enter to select", True, "gray")
        instruction_rect = instruction_text.get_rect()
        instruction_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 150)
        screen.blit(instruction_text, instruction_rect)
    
    def reset(self):
        """Reset menu to default state"""
        self.selected_option = 0