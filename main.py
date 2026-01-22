import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, SCORE_SMALL_ASTEROID, SCORE_MEDIUM_ASTEROID, SCORE_LARGE_ASTEROID, ASTEROID_MIN_RADIUS
from logger import log_state, log_event
from player import Player
from asteroidfield import AsteroidField
from asteroid import Asteroid
from shot import Shot


def main():
    pygame.init()
    
    


    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Create the game window using constants
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    # Clock to limit FPS and calculate delta time
    clock = pygame.time.Clock()
    dt = 0
    
    score = 0
    
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable)
    # Create the player ship in the center of the screen
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    running = True
    while running:
        # Log current game state (throttled internally)
        log_state()
        
        # Handle events (including window close)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        
        updatable.update(dt)
        
        # Check for player-asteroid collisions
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit(0)   # Exit with success code

        
        # Bullet-Asteroid collisions
        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()     # Remove bullet
                    
                    # Award score based on asteroid size
                    if asteroid.radius <= ASTEROID_MIN_RADIUS:
                        score += SCORE_SMALL_ASTEROID
                    elif asteroid.radius <= ASTEROID_MIN_RADIUS * 2:
                        score += SCORE_MEDIUM_ASTEROID
                    else:
                        score += SCORE_LARGE_ASTEROID
                    
                    asteroid.split()
                    break           # Optional: one bullet hits one asteroid
                    
        # Clear the screen with black
        screen.fill("black")
        
        # Render and draw score
        font = pygame.font.Font(None, 36)
        score_text = font.render(f"Score: {score}", True, "white")
        screen.blit(score_text, (10, 10))  # Top-left corner

        # Draw all drawable objects (will include player)
        for obj in drawable:
            obj.draw(screen)

        
        # Update / refresh the display
        pygame.display.flip()
        
        # Limit to 60 FPS and calculate dt (time since last frame in seconds)
        dt = clock.tick(60) / 1000
    
    # Clean up pygame when the loop exits
    pygame.quit()

if __name__ == "__main__":
    main()
