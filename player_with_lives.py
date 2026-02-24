import pygame
from circleshape import CircleShape
from shot import Shot
from constants import (PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, 
                      PLAYER_SHOT_SPEED, PLAYER_SHOOT_COOLDOWN_SECONDS, 
                      INVINCIBILITY_DURATION, BLINK_FREQUENCY)

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shoot_cooldown = 0
        self.invincible_timer = 0
        self.blink_timer = 0
        self.visible = True  # For blinking effect
        
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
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
        # Only draw if visible (for blinking effect)
        if self.visible:
            pygame.draw.polygon(screen, "white", self.triangle(), width=LINE_WIDTH)
        
        # Optional: Draw invincibility indicator
        if self.is_invincible():
            # Draw a faint circle around the player to show invincibility
            pygame.draw.circle(screen, "blue", self.position, self.radius + 5, 1)
            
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
        
        # Handle input
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_SPACE]:
            self.shoot()
            
    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector
        
    def shoot(self):
        if self.shoot_cooldown > 0:
            return
        shot = Shot(self.position.x, self.position.y)
        shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOT_SPEED
        self.shoot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS