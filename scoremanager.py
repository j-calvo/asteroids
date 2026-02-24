import pygame
from constants import SCREEN_WIDTH

class ScoreManager:
    def __init__(self):
        self.score = 0
        self.font = pygame.font.Font(None, 36)
    
    def add_points(self, points=1):
        self.score += points
    
    def get_score(self):
        return self.score
    
    def draw(self, screen):
        score_text = self.font.render(f"Score: {self.score}", True, "white")
        score_rect = score_text.get_rect()
        score_rect.topright = (SCREEN_WIDTH - 10, 10)
        screen.blit(score_text, score_rect)
    
    def reset(self):
        self.score = 0