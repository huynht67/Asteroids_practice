import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state

def main():
    pygame.init()
    
    # Create the game window using constants from constants.py
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    # Game loop control variable
    running = True
    
    while running:
        # Log current game state (this is throttled internally by logger.py)
        log_state()
        
        # Handle all events (including window close)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        # Clear the screen with black color
        screen.fill("black")
        
        # Update the display (this makes the black screen visible)
        pygame.display.flip()
    
    # Clean up pygame when the loop exits
    pygame.quit()

if __name__ == "__main__":
    main()
