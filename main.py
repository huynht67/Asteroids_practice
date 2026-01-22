import pygame
import sys
from constants import (
    SCREEN_WIDTH, SCREEN_HEIGHT,
    PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOOT_SPEED,
    PLAYER_SHOOT_COOLDOWN_SECONDS,
    ASTEROID_MIN_RADIUS, ASTEROID_KINDS, ASTEROID_SPAWN_RATE_SECONDS, ASTEROID_MAX_RADIUS,
    SHOT_RADIUS,
    SCORE_LARGE_ASTEROID, SCORE_MEDIUM_ASTEROID, SCORE_SMALL_ASTEROID,
    GAME_OVER_FONT_SIZE, MENU_FONT_SIZE
)
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

# Global references for reset (updated in reset_game)
player = None
asteroid_field = None
score = 0
shots = None
updatable = None
drawable = None
asteroids = None

def reset_game():
    """Reset the game state for restart"""
    global player, asteroid_field, score, shots, updatable, drawable, asteroids
    
    # Clear all existing sprites/groups
    if updatable:
        for obj in updatable:
            obj.kill()
    
    # Recreate groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    # Re-assign containers
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable)
    
    # Recreate player and field
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()
    
    # Reset score
    score = 0

def main():
    global player, asteroid_field, score, shots, updatable, drawable, asteroids
    
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Asteroids")
    
    clock = pygame.time.Clock()
    dt = 0
    
    # Initialize game state
    reset_game()
    
    game_over = False
    
    while True:
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if game_over and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    reset_game()
                    game_over = False
                elif event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()
        
        if not game_over:
            # Normal gameplay
            log_state()
            
            updatable.update(dt)
            
            # Player-Asteroid collision
            for asteroid in asteroids:
                if player.collides_with(asteroid):
                    log_event("player_hit")
                    game_over = True
                    break
            
            # Bullet-Asteroid collisions
            for asteroid in asteroids:
                for shot in shots:
                    if shot.collides_with(asteroid):
                        log_event("asteroid_shot")
                        
                        # Award points
                        if asteroid.radius == ASTEROID_MIN_RADIUS * 3:
                            score += SCORE_LARGE_ASTEROID
                        elif asteroid.radius == ASTEROID_MIN_RADIUS * 2:
                            score += SCORE_MEDIUM_ASTEROID
                        else:
                            score += SCORE_SMALL_ASTEROID
                        
                        shot.kill()
                        asteroid.split()
                        break
            
            # Draw everything
            screen.fill("black")
            
            # Draw score (always visible)
            font = pygame.font.Font(None, 36)
            score_text = font.render(f"Score: {score}", True, "white")
            screen.blit(score_text, (10, 10))
            
            for obj in drawable:
                obj.draw(screen)
            
            pygame.display.flip()
            
            dt = clock.tick(60) / 1000
        
        else:
            # Game Over screen
            screen.fill("black")
            
            # Game Over title
            font_large = pygame.font.Font(None, GAME_OVER_FONT_SIZE)
            go_text = font_large.render("GAME OVER", True, "red")
            screen.blit(go_text, (SCREEN_WIDTH // 2 - go_text.get_width() // 2, 200))
            
            # Final score
            font = pygame.font.Font(None, MENU_FONT_SIZE)
            final_score = font.render(f"Final Score: {score}", True, "white")
            screen.blit(final_score, (SCREEN_WIDTH // 2 - final_score.get_width() // 2, 300))
            
            # Instructions
            restart_text = font.render("Press R to Restart", True, "white")
            screen.blit(restart_text, (SCREEN_WIDTH // 2 - restart_text.get_width() // 2, 380))
            
            quit_text = font.render("Press Q to Quit", True, "white")
            screen.blit(quit_text, (SCREEN_WIDTH // 2 - quit_text.get_width() // 2, 420))
            
            pygame.display.flip()
            
            # Still tick clock to avoid 100% CPU
            clock.tick(60)
    
    pygame.quit()

if __name__ == "__main__":
    main()