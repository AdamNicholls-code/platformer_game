# Platformer Game

A simple 2D side-scrolling platformer game created in Python using pygame.

## Features

- **Player Character**: A cute smiley face that you control
- **Movement**: Use WASD or arrow keys to move left and right
- **Jumping**: Press Space to jump (you can double jump!)
- **Scrolling World**: The camera follows the player as you progress
- **Random Platforms**: Each game generates a new random level layout
- **Coin Collection**: Collect yellow coins scattered throughout the level for points
- **Goal**: Reach the green flag at the end to win the game
- **Distance Tracking**: The game shows roughly how far you are from the goal

## How to Play

1. **Movement Controls**:
   - `A` or `Left Arrow` - Move left
   - `D` or `Right Arrow` - Move right
   - `W`, `Space`, or `Up Arrow` - Jump (can double jump!)

2. **Objective**:
   - Navigate through the randomly generated platforms
   - Collect coins to increase your score (10 points each)
   - Reach the green flag at the end to win (100 bonus points)
   - The goal is at least 3 screens away from the start

3. **Tips**:
   - Use double jump to reach higher or farther platforms
   - Don't worry if you fall - the game will respawn you on a safe platform
   - Try to collect as many coins as possible for a higher score

## Installation and Running

1. Make sure you have Python installed
2. Install pygame: `pip install pygame`
3. Run the game: `python platformer_game.py`

## Technical Details

- Written in Python with pygame
- Heavily commented code for educational purposes
- Simple physics simulation with gravity and collision detection
- Random level generation with constraints to ensure playability
- Camera system for smooth scrolling

## Code Structure

The game is organized into several main classes:

- **Player**: Handles the player character, movement, physics, and collisions
- **Game**: Manages the overall game state, level generation, and game loop

The code is written to be easily understood by beginners, with extensive comments explaining each part of the game logic.

Enjoy playing!