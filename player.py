
import pygame
from circleshape import CircleShape
from shot import Shot
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOT_SPEED, PLAYER_SHOOT_COOLDOWN_SECONDS, INVINCIBILITY_DURATION, BLINK_FREQUENCY, PLAYER_INITIAL_ROTATION
from collision_utils import circle_triangle_collision

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = PLAYER_INITIAL_ROTATION
        self.shoot_cooldown = 0
        self.invincible_timer = 0
        self.blink_timer = 0
        self.visible = True  # For blinking effect
        
    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def collides_with(self, other):
        """
        Override collision detection to use triangle collision for the player.
        This checks if the other object (assumed to be circular) collides with this triangle.
        """
        if hasattr(other, 'radius'):
            # Other object is circular (like asteroids)
            return circle_triangle_collision(other.position, other.radius, self.triangle())
        else:
            # Fallback to original circular collision
            return super().collides_with(other)
        
    def is_invincible(self):
        """Check if player is currently invincible"""
        return self.invincible_timer > 0
    
    def make_invincible(self):
        """Make player invincible for the duration specified in constants"""
        self.invincible_timer = INVINCIBILITY_DURATION
        self.blink_timer = 0
        self.visible = True
    
    def can_collide_with_asteroids(self):
        """Check if player can collide with asteroids (not invincible)"""
        return not self.is_invincible()
    
    def draw(self, screen):
        """Only draw if visible (for blinking effect during invincibility)"""
        if self.visible:
            pygame.draw.polygon(screen, "purple", self.triangle(), width=LINE_WIDTH)
        
    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt
    
    def update(self, dt):
        # Update cooldowns
        self.shoot_cooldown -= dt
        
        # Handle invincibility and blinking
        if self.is_invincible():
            self.invincible_timer -= dt
            self.blink_timer += dt
            
            # Toggle visibility for blinking effect
            if self.blink_timer >= BLINK_FREQUENCY:
                self.visible = not self.visible
                self.blink_timer = 0
            
            # End invincibility
            if self.invincible_timer <= 0:
                self.visible = True  # Make sure player is visible when invincibility ends
        
        # Handle input - both WASD and Arrow keys
        keys = pygame.key.get_pressed()

        # Rotation controls (A/D or Left/Right arrows)
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.rotate(-dt)
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.rotate(dt)
        
        # Movement controls (W/S or Up/Down arrows)
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.move(dt)
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.move(-dt)
        
        # Shooting (Spacebar)
        if keys[pygame.K_SPACE]:
            self.shoot()
            
    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector
        
    def shoot(self):
        if (self.shoot_cooldown > 0):
            return
        shot = Shot(self.position.x, self.position.y)
        shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOT_SPEED
        self.shoot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS