import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player
from asteroidfield import AsteroidField
from asteroid import Asteroid


def main():
    pygame.init()

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()

    # Create the game window using constants
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    # Clock to limit FPS and calculate delta time
    clock = pygame.time.Clock()
    dt = 0
    
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)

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

        # Clear the screen with black
        screen.fill("black")
        
        # Draw the player triangle
        #player.draw(screen)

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
