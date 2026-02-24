import pygame
import random
from constants import SCREEN_WIDTH, SCREEN_HEIGHT

class Star:
    def __init__(self):
        self.x = random.randint(0, SCREEN_WIDTH)
        self.y = random.randint(0, SCREEN_HEIGHT)
        self.brightness = random.randint(50, 255)  # Varying brightness
        self.size = random.choice([1, 1, 1, 2])  # Mostly small stars, some medium
        self.twinkle_speed = random.uniform(0.5, 2.0)  # How fast it twinkles
        self.twinkle_offset = random.uniform(0, 6.28)  # Random starting phase
        self.base_brightness = self.brightness
        
    def update(self, dt):
        """Update star twinkling effect"""
        import math
        self.twinkle_offset += self.twinkle_speed * dt
        # Create subtle twinkling effect
        twinkle_factor = 0.3 * math.sin(self.twinkle_offset)
        self.brightness = max(30, min(255, self.base_brightness + (twinkle_factor * 50)))
    
    def draw(self, screen):
        """Draw the star"""
        color = (int(self.brightness), int(self.brightness), int(self.brightness))
        if self.size == 1:
            screen.set_at((int(self.x), int(self.y)), color)
        else:
            pygame.draw.circle(screen, color, (int(self.x), int(self.y)), self.size)

class Starfield:
    def __init__(self, num_stars=200):
        self.stars = []
        self.num_stars = num_stars
        self.generate_stars()
        
    def generate_stars(self):
        """Generate the initial starfield"""
        self.stars = [Star() for _ in range(self.num_stars)]
    
    def update(self, dt):
        """Update all stars"""
        for star in self.stars:
            star.update(dt)
    
    def draw(self, screen):
        """Draw all stars"""
        for star in self.stars:
            star.draw(screen)

class NebulaStarfield(Starfield):
    """Enhanced starfield with subtle nebula-like background"""
    
    def __init__(self, num_stars=250):
        super().__init__(num_stars)
        self.nebula_points = self.generate_nebula_points()
    
    def generate_nebula_points(self):
        """Generate subtle nebula background points"""
        points = []
        for _ in range(50):  # Fewer, larger nebula points
            x = random.randint(0, SCREEN_WIDTH)
            y = random.randint(0, SCREEN_HEIGHT)
            radius = random.randint(30, 80)
            color_intensity = random.randint(5, 15)  # Very subtle
            color_hue = random.choice(['blue', 'purple', 'red'])
            points.append({
                'x': x, 'y': y, 'radius': radius, 
                'intensity': color_intensity, 'hue': color_hue
            })
        return points
    
    def draw_nebula(self, screen):
        """Draw subtle nebula background"""
        for point in self.nebula_points:
            if point['hue'] == 'blue':
                color = (0, 0, point['intensity'])
            elif point['hue'] == 'purple':
                color = (point['intensity'], 0, point['intensity'])
            else:  # red
                color = (point['intensity'], 0, 0)
            
            # Create a surface for the nebula point with alpha
            nebula_surface = pygame.Surface((point['radius'] * 2, point['radius'] * 2))
            nebula_surface.set_alpha(30)  # Very transparent
            pygame.draw.circle(nebula_surface, color, (point['radius'], point['radius']), point['radius'])
            
            screen.blit(nebula_surface, (point['x'] - point['radius'], point['y'] - point['radius']))
    
    def draw(self, screen):
        """Draw nebula background and stars"""
        self.draw_nebula(screen)
        super().draw(screen)

class SimpleStarfield(Starfield):
    """Simple, performance-optimized starfield"""
    
    def __init__(self, num_stars=150):
        # Initialize star colors BEFORE calling super().__init__()
        self.star_colors = [
            (255, 255, 255),  # White
            (255, 255, 200),  # Warm white
            (200, 200, 255),  # Cool white
            (255, 200, 200),  # Warm tint
        ]
        # Initialize other attributes
        self.stars = []
        self.num_stars = num_stars
        # Generate stars manually instead of calling super().__init__()
        self.generate_stars()
    
    def generate_stars(self):
        """Generate simple stars with fixed properties"""
        self.stars = []
        for _ in range(self.num_stars):
            star = {
                'x': random.randint(0, SCREEN_WIDTH),
                'y': random.randint(0, SCREEN_HEIGHT),
                'color': random.choice(self.star_colors),
                'size': random.choice([1, 1, 1, 2])  # Mostly size 1
            }
            self.stars.append(star)
    
    def update(self, dt):
        """Simple stars don't need updates"""
        pass
    
    def draw(self, screen):
        """Draw simple stars"""
        for star in self.stars:
            if star['size'] == 1:
                screen.set_at((star['x'], star['y']), star['color'])
            else:
                pygame.draw.circle(screen, star['color'], (star['x'], star['y']), star['size'])