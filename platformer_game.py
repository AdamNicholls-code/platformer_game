"""
Platformer Game - A simple 2D side-scrolling platform game
This game is designed to be easily understood by beginners
All code is heavily commented to explain what each part does
"""

# Import the pygame library - this gives us tools to make games
import pygame
import random
import math

# Initialize pygame - this sets up all the pygame systems
pygame.init()

# Game constants - these numbers control how the game works
# We use CAPITAL LETTERS for constants (values that don't change)
SCREEN_WIDTH = 800  # How wide our game window is in pixels
SCREEN_HEIGHT = 600  # How tall our game window is in pixels
GRAVITY = 0.8  # How fast things fall down (higher = falls faster)
JUMP_SPEED = -15  # How fast the player jumps up (negative because up is negative in pygame)
MOVE_SPEED = 5  # How fast the player moves left and right
FPS = 60  # How many times per second the game updates (frames per second)

# Colors - we define colors as tuples of (Red, Green, Blue) values from 0-255
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 100, 255)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)
RED = (255, 0, 0)
BROWN = (139, 69, 19)

class Player:
    """
    The Player class represents our game character (the smiley face)
    This class keeps track of the player's position, movement, and state
    """
    
    def __init__(self, x, y):
        """
        Initialize the player - this runs when we create a new player
        x and y are the starting position coordinates
        """
        self.x = x  # Player's horizontal position
        self.y = y  # Player's vertical position
        self.width = 40  # How wide the player is
        self.height = 40  # How tall the player is
        self.vel_x = 0  # Horizontal velocity (how fast moving left/right)
        self.vel_y = 0  # Vertical velocity (how fast moving up/down)
        self.on_ground = False  # Is the player standing on a platform?
        self.jumps_left = 2  # How many jumps the player has left (for double jump)
    
    def update(self, platforms, coins):
        """
        Update the player's position and handle physics
        This function is called every frame of the game
        platforms is a list of all the platforms in the game
        coins is a list of all the coins in the game
        """
        # Handle horizontal movement
        keys = pygame.key.get_pressed()  # Get which keys are currently pressed
        self.vel_x = 0  # Reset horizontal velocity
        
        # Move left if A or LEFT arrow key is pressed
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.vel_x = -MOVE_SPEED
        
        # Move right if D or RIGHT arrow key is pressed
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.vel_x = MOVE_SPEED
        
        # Handle jumping
        if (keys[pygame.K_SPACE] or keys[pygame.K_w] or keys[pygame.K_UP]) and self.jumps_left > 0:
            # Only jump if we haven't already jumped this frame
            # We use a simple check to prevent holding space from continuously jumping
            if not hasattr(self, 'jump_pressed') or not self.jump_pressed:
                self.vel_y = JUMP_SPEED
                self.jumps_left -= 1
                self.jump_pressed = True
        else:
            self.jump_pressed = False
        
        # Apply gravity to make the player fall
        self.vel_y += GRAVITY
        
        # Update position based on velocity
        self.x += self.vel_x
        self.y += self.vel_y
        
        # Safety check - if player falls too far below the screen, reset to a safe position
        if self.y > SCREEN_HEIGHT + 100:
            # Find the nearest platform behind the player to respawn on
            safe_platform = None
            for platform in platforms:
                if platform['x'] <= self.x:
                    if safe_platform is None or platform['x'] > safe_platform['x']:
                        safe_platform = platform
            
            if safe_platform:
                self.x = safe_platform['x'] + 20
                self.y = safe_platform['y'] - self.height
            else:
                # If no platform found, reset to start
                self.x = 100
                self.y = 400
            
            self.vel_y = 0
            self.jumps_left = 2
        
        # Check collision with platforms
        self.check_collisions(platforms)
        
        # Check collision with coins
        score_gained = self.check_coin_collisions(coins)
        return score_gained
    
    def check_collisions(self, platforms):
        """
        Check if the player is hitting any platforms
        This prevents the player from falling through platforms
        """
        # Create a rectangle representing the player's position
        player_rect = pygame.Rect(self.x, self.y, self.width, self.height)
        
        # Assume player is not on ground until we find otherwise
        self.on_ground = False
        
        # Check each platform for collision
        for platform in platforms:
            platform_rect = pygame.Rect(platform['x'], platform['y'], platform['width'], platform['height'])
            
            # If player rectangle overlaps with platform rectangle
            if player_rect.colliderect(platform_rect):
                # Figure out which side of the platform we hit
                
                # If player is falling down and hits top of platform
                if self.vel_y > 0 and self.y < platform['y']:
                    self.y = platform['y'] - self.height  # Put player on top of platform
                    self.vel_y = 0  # Stop falling
                    self.on_ground = True  # Player is now on ground
                    self.jumps_left = 2  # Reset double jump
                
                # If player hits bottom of platform while going up
                elif self.vel_y < 0 and self.y > platform['y']:
                    self.y = platform['y'] + platform['height']  # Put player below platform
                    self.vel_y = 0  # Stop moving up
                
                # If player hits left side of platform
                elif self.vel_x > 0 and self.x < platform['x']:
                    self.x = platform['x'] - self.width  # Put player to left of platform
                
                # If player hits right side of platform
                elif self.vel_x < 0 and self.x > platform['x']:
                    self.x = platform['x'] + platform['width']  # Put player to right of platform
    
    def check_coin_collisions(self, coins):
        """
        Check if the player is touching any coins and collect them
        Returns the score gained from collecting coins
        """
        score_gained = 0
        player_rect = pygame.Rect(self.x, self.y, self.width, self.height)
        
        for coin in coins:
            if not coin['collected']:  # Only check coins that haven't been collected
                # Create a rectangle for the coin (coins are 20x20 pixels)
                coin_rect = pygame.Rect(coin['x'], coin['y'], 20, 20)
                
                # Check if player rectangle overlaps with coin rectangle
                if player_rect.colliderect(coin_rect):
                    coin['collected'] = True  # Mark coin as collected
                    score_gained += 10  # Each coin is worth 10 points
        
        return score_gained
    
    def draw(self, screen, camera_x):
        """
        Draw the player on the screen
        screen is the pygame surface we draw on
        camera_x is how far the camera has scrolled (for scrolling effect)
        """
        # Calculate where to draw the player on screen (accounting for camera)
        screen_x = self.x - camera_x
        
        # Draw the smiley face
        # First draw a yellow circle for the head
        pygame.draw.circle(screen, YELLOW, 
                         (int(screen_x + self.width//2), int(self.y + self.height//2)), 
                         self.width//2)
        
        # Draw the eyes (two small black circles)
        eye_size = 3
        left_eye_x = int(screen_x + self.width//2 - 8)
        right_eye_x = int(screen_x + self.width//2 + 8)
        eye_y = int(self.y + self.height//2 - 5)
        pygame.draw.circle(screen, BLACK, (left_eye_x, eye_y), eye_size)
        pygame.draw.circle(screen, BLACK, (right_eye_x, eye_y), eye_size)
        
        # Draw the smile (a curved line made of small circles)
        smile_y = int(self.y + self.height//2 + 8)
        for i in range(-8, 9, 2):
            smile_x = int(screen_x + self.width//2 + i)
            # Create a slight curve for the smile
            curve_offset = int(abs(i) * 0.3)
            pygame.draw.circle(screen, BLACK, (smile_x, smile_y - curve_offset), 1)

class Game:
    """
    The main Game class that controls everything
    This class manages the game loop, platforms, camera, and overall game state
    """
    
    def __init__(self):
        """
        Initialize the game - set up the window and create game objects
        """
        # Create the game window
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Platformer Game - Use WASD or Arrow Keys to move, Space to jump")
        
        # Create a clock to control game speed
        self.clock = pygame.time.Clock()
        
        # Create the player at starting position
        self.player = Player(100, 400)
        
        # Camera position (how far we've scrolled)
        self.camera_x = 0
        
        # Generate platforms for the level
        self.platforms = self.generate_platforms()
        
        # Generate coins to collect
        self.coins = self.generate_coins()
        
        # Create the goal at the end of the level (at least 3 screens away)
        self.goal = {
            'x': SCREEN_WIDTH * 3 + 100,  # Place goal beyond 3 screens
            'y': 300,
            'width': 60,
            'height': 80,
            'reached': False
        }
        
        # Game state
        self.running = True
        self.score = 0
        self.game_won = False
        
    def generate_platforms(self):
        """
        Generate random platforms for the level
        Returns a list of platform dictionaries
        Each platform has x, y, width, and height
        This ensures platforms are reachable and the game remains playable
        """
        platforms = []
        
        # Start with a platform at the beginning
        platforms.append({
            'x': 0,
            'y': SCREEN_HEIGHT - 50,
            'width': 200,
            'height': 50
        })
        
        # Generate platforms across multiple screens
        current_x = 150  # Start placing platforms after the first one
        target_distance = SCREEN_WIDTH * 3 + 200  # Go beyond 3 screens for the goal
        last_platform_y = SCREEN_HEIGHT - 50  # Keep track of last platform height
        
        while current_x < target_distance:
            # Random platform dimensions
            platform_width = random.randint(100, 180)  # Make platforms a bit wider for easier jumping
            platform_height = random.randint(20, 40)
            
            # Vertical position - don't make it too hard to reach
            # Keep platforms within reasonable jumping distance of the last one
            max_y_diff = 120  # Maximum vertical difference between platforms
            min_y = max(100, last_platform_y - max_y_diff)  # Don't go too high
            max_y = min(SCREEN_HEIGHT - 100, last_platform_y + max_y_diff)  # Don't go too low
            
            platform_y = random.randint(int(min_y), int(max_y))
            
            # Horizontal spacing - make sure platforms are reachable with double jump
            # Closer platforms for vertical differences, further for same level
            if abs(platform_y - last_platform_y) > 60:
                gap_x = random.randint(80, 120)  # Closer gaps for big height differences
            else:
                gap_x = random.randint(100, 150)  # Can be further apart on same level
            
            platform_x = current_x + gap_x
            
            platforms.append({
                'x': platform_x,
                'y': platform_y,
                'width': platform_width,
                'height': platform_height
            })
            
            current_x = platform_x + platform_width
            last_platform_y = platform_y
        
        # Add a final platform near the goal to make it easier to reach
        platforms.append({
            'x': SCREEN_WIDTH * 3 + 50,
            'y': 400,
            'width': 150,
            'height': 30
        })
        
        return platforms
    
    def generate_coins(self):
        """
        Generate coins scattered throughout the level
        Returns a list of coin dictionaries
        Each coin has x, y coordinates and whether it's collected
        """
        coins = []
        
        # Place coins on and around platforms
        for platform in self.platforms:
            # Sometimes place a coin on top of the platform
            if random.random() < 0.7:  # 70% chance of coin on platform
                coin_x = platform['x'] + random.randint(20, platform['width'] - 20)
                coin_y = platform['y'] - 30  # Place coin above platform
                coins.append({
                    'x': coin_x,
                    'y': coin_y,
                    'collected': False
                })
            
            # Sometimes place a coin floating near the platform
            if random.random() < 0.3:  # 30% chance of floating coin
                coin_x = platform['x'] + platform['width'] + random.randint(20, 60)
                coin_y = platform['y'] - random.randint(50, 100)
                coins.append({
                    'x': coin_x,
                    'y': coin_y,
                    'collected': False
                })
        
        return coins
    
    def update_camera(self):
        """
        Update camera position to follow the player
        This creates the scrolling effect
        """
        # Keep the player roughly in the center-left of the screen
        target_camera_x = self.player.x - SCREEN_WIDTH // 3
        
        # Don't scroll past the beginning of the level
        if target_camera_x < 0:
            target_camera_x = 0
        
        self.camera_x = target_camera_x
    
    def draw(self):
        """
        Draw everything on the screen
        """
        # Clear the screen with a sky blue color
        self.screen.fill((135, 206, 235))
        
        # Draw platforms
        for platform in self.platforms:
            # Only draw platforms that are visible on screen
            screen_x = platform['x'] - self.camera_x
            if screen_x + platform['width'] >= 0 and screen_x <= SCREEN_WIDTH:
                pygame.draw.rect(self.screen, BROWN, 
                               (screen_x, platform['y'], platform['width'], platform['height']))
        
        # Draw coins
        for coin in self.coins:
            if not coin['collected']:  # Only draw coins that haven't been collected
                screen_x = coin['x'] - self.camera_x
                # Only draw coins that are visible on screen
                if screen_x >= -20 and screen_x <= SCREEN_WIDTH:
                    # Draw coin as a yellow circle with a darker outline
                    pygame.draw.circle(self.screen, YELLOW, 
                                     (int(screen_x + 10), int(coin['y'] + 10)), 10)
                    pygame.draw.circle(self.screen, (255, 215, 0), 
                                     (int(screen_x + 10), int(coin['y'] + 10)), 10, 2)
                    # Add a simple "$" symbol (drawn as lines)
                    pygame.draw.line(self.screen, BLACK, 
                                   (int(screen_x + 10), int(coin['y'] + 5)), 
                                   (int(screen_x + 10), int(coin['y'] + 15)), 2)
        
        # Draw the goal
        goal_screen_x = self.goal['x'] - self.camera_x
        if goal_screen_x >= -self.goal['width'] and goal_screen_x <= SCREEN_WIDTH:
            # Draw goal as a green flag
            pygame.draw.rect(self.screen, GREEN, 
                           (goal_screen_x, self.goal['y'], self.goal['width'], self.goal['height']))
            # Add some decoration to make it look like a flag
            pygame.draw.polygon(self.screen, RED, [
                (goal_screen_x + 10, self.goal['y'] + 10),
                (goal_screen_x + 50, self.goal['y'] + 20),
                (goal_screen_x + 10, self.goal['y'] + 30)
            ])
        
        # Draw the player
        self.player.draw(self.screen, self.camera_x)
        
        # Draw score and game info
        font = pygame.font.Font(None, 36)
        score_text = font.render(f"Score: {self.score}", True, BLACK)
        self.screen.blit(score_text, (10, 10))
        
        # Show coins collected
        total_coins = len([coin for coin in self.coins])
        collected_coins = len([coin for coin in self.coins if coin['collected']])
        coin_text = font.render(f"Coins: {collected_coins}/{total_coins}", True, BLACK)
        self.screen.blit(coin_text, (10, 50))
        
        # Show distance to goal (roughly)
        distance_to_goal = max(0, (self.goal['x'] - self.player.x) // 100)
        if distance_to_goal > 0 and not self.game_won:
            distance_text = font.render(f"Goal: ~{distance_to_goal} screens away", True, BLACK)
            self.screen.blit(distance_text, (10, 90))
        
        # Show win message if game is won
        if self.game_won:
            win_font = pygame.font.Font(None, 48)
            win_text = win_font.render("YOU WON! Great job reaching the goal!", True, GREEN)
            text_rect = win_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2))
            pygame.draw.rect(self.screen, WHITE, text_rect.inflate(40, 20))
            pygame.draw.rect(self.screen, BLACK, text_rect.inflate(40, 20), 3)
            self.screen.blit(win_text, text_rect)
            
            # Show final score below win message
            final_score_text = font.render(f"Final Score: {self.score}", True, BLACK)
            score_rect = final_score_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 60))
            self.screen.blit(final_score_text, score_rect)
        
        # Update the display
        pygame.display.flip()
    
    def run(self):
        """
        Main game loop - this keeps the game running
        """
        print("Starting Platformer Game!")
        print("Controls:")
        print("  WASD or Arrow Keys - Move")
        print("  Space - Jump (can double jump!)")
        print("  Collect coins for points!")
        print("  Reach the green flag to win!")
        print("  Close window to quit")
        
        while self.running:
            # Handle events (like closing the window)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
            
            # Update game objects
            score_gained = self.player.update(self.platforms, self.coins)
            if score_gained:
                self.score += score_gained
            
            # Check if player reached the goal
            player_rect = pygame.Rect(self.player.x, self.player.y, self.player.width, self.player.height)
            goal_rect = pygame.Rect(self.goal['x'], self.goal['y'], self.goal['width'], self.goal['height'])
            if player_rect.colliderect(goal_rect) and not self.goal['reached']:
                self.goal['reached'] = True
                self.game_won = True
                self.score += 100  # Bonus points for reaching the goal
                print("Congratulations! You reached the goal!")
            
            # Update camera
            self.update_camera()
            
            # Draw everything
            self.draw()
            
            # Control game speed (60 FPS)
            self.clock.tick(FPS)
        
        # Quit pygame when done
        pygame.quit()

# This is the main part of the program
# It only runs if this file is run directly (not imported)
if __name__ == "__main__":
    # Create and run the game
    game = Game()
    game.run()