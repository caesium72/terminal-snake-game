#!/usr/bin/env python3
"""
Terminal Snake Game
A classic Snake game implementation using Python's curses library.

Controls:
- Arrow keys or WASD to move
- Q to quit
- R to restart after game over

Features:
- Score tracking
- Game over detection
- Food spawning
- Collision detection
- Smooth gameplay
"""

import curses
import random
import time
from enum import Enum
from collections import deque


class Direction(Enum):
    UP = (-1, 0)
    DOWN = (1, 0)
    LEFT = (0, -1)
    RIGHT = (0, 1)


class SnakeGame:
    def __init__(self, stdscr):
        self.stdscr = stdscr
        self.height, self.width = stdscr.getmaxyx()
        
        # Game settings
        self.game_speed = 150  # milliseconds between moves
        self.score = 0
        self.high_score = 0
        
        # Initialize colors
        curses.start_color()
        curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)  # Snake
        curses.init_pair(2, curses.COLOR_RED, curses.COLOR_BLACK)    # Food
        curses.init_pair(3, curses.COLOR_YELLOW, curses.COLOR_BLACK) # Score
        curses.init_pair(4, curses.COLOR_WHITE, curses.COLOR_RED)    # Game Over
        
        # Game state
        self.reset_game()
        
    def reset_game(self):
        """Reset the game to initial state"""
        # Snake starts in the middle
        start_y = self.height // 2
        start_x = self.width // 2
        self.snake = deque([(start_y, start_x), (start_y, start_x - 1), (start_y, start_x - 2)])
        self.direction = Direction.RIGHT
        self.score = 0
        
        # Place initial food
        self.place_food()
        
    def place_food(self):
        """Place food at random location not occupied by snake"""
        while True:
            food_y = random.randint(2, self.height - 3)  # Leave space for borders and UI
            food_x = random.randint(1, self.width - 2)
            if (food_y, food_x) not in self.snake:
                self.food = (food_y, food_x)
                break
                
    def draw_border(self):
        """Draw game border"""
        # Top and bottom borders
        for x in range(self.width - 1):  # Avoid bottom-right corner
            self.stdscr.addch(0, x, '#')
            if self.height > 1:
                self.stdscr.addch(self.height - 1, x, '#')
        
        # Left and right borders
        for y in range(self.height - 1):  # Avoid bottom-right corner
            self.stdscr.addch(y, 0, '#')
            if self.width > 1:
                self.stdscr.addch(y, self.width - 1, '#')
            
    def draw_snake(self):
        """Draw the snake"""
        for i, (y, x) in enumerate(self.snake):
            if 0 < y < self.height - 1 and 0 < x < self.width - 1:
                if i == 0:  # Head
                    self.stdscr.addch(y, x, '@', curses.color_pair(1) | curses.A_BOLD)
                else:  # Body
                    self.stdscr.addch(y, x, '#', curses.color_pair(1))
                    
    def draw_food(self):
        """Draw the food"""
        y, x = self.food
        if 0 < y < self.height - 1 and 0 < x < self.width - 1:
            self.stdscr.addch(y, x, '*', curses.color_pair(2) | curses.A_BOLD)
            
    def draw_ui(self):
        """Draw score and instructions"""
        score_text = f"Score: {self.score}"
        high_score_text = f"High Score: {self.high_score}"
        controls_text = "Controls: Arrow Keys/WASD | Q:Quit | R:Restart"
        
        # Draw at top of screen with safety checks
        if self.height > 2 and self.width > len(score_text) + 4:
            self.stdscr.addstr(1, 2, score_text, curses.color_pair(3))
        if self.height > 2 and self.width > len(high_score_text) + 17:
            self.stdscr.addstr(1, 15, high_score_text, curses.color_pair(3))
        
        # Draw controls at bottom with safety checks
        if self.height > 3 and len(controls_text) < self.width - 4:
            self.stdscr.addstr(self.height - 2, 2, controls_text)
            
    def get_input(self):
        """Get user input and update direction"""
        self.stdscr.timeout(self.game_speed)
        key = self.stdscr.getch()
        
        # Map keys to directions
        key_mapping = {
            ord('w'): Direction.UP, ord('W'): Direction.UP, curses.KEY_UP: Direction.UP,
            ord('s'): Direction.DOWN, ord('S'): Direction.DOWN, curses.KEY_DOWN: Direction.DOWN,
            ord('a'): Direction.LEFT, ord('A'): Direction.LEFT, curses.KEY_LEFT: Direction.LEFT,
            ord('d'): Direction.RIGHT, ord('D'): Direction.RIGHT, curses.KEY_RIGHT: Direction.RIGHT,
        }
        
        if key in key_mapping:
            new_direction = key_mapping[key]
            # Prevent snake from going backward into itself
            if new_direction.value != (-self.direction.value[0], -self.direction.value[1]):
                self.direction = new_direction
                
        return key
        
    def move_snake(self):
        """Move snake in current direction"""
        head_y, head_x = self.snake[0]
        dy, dx = self.direction.value
        new_head = (head_y + dy, head_x + dx)
        
        # Check collision with walls
        if (new_head[0] <= 0 or new_head[0] >= self.height - 1 or 
            new_head[1] <= 0 or new_head[1] >= self.width - 1):
            return False
            
        # Check collision with self
        if new_head in self.snake:
            return False
            
        # Add new head
        self.snake.appendleft(new_head)
        
        # Check if food eaten
        if new_head == self.food:
            self.score += 10
            if self.score > self.high_score:
                self.high_score = self.score
            self.place_food()
            # Speed up slightly as score increases
            self.game_speed = max(80, 150 - (self.score // 50) * 10)
        else:
            # Remove tail if no food eaten
            self.snake.pop()
            
        return True
        
    def game_over_screen(self):
        """Display game over screen"""
        self.stdscr.clear()
        
        # Game over messages
        game_over_text = "GAME OVER!"
        score_text = f"Final Score: {self.score}"
        high_score_text = f"High Score: {self.high_score}"
        restart_text = "Press 'R' to restart or 'Q' to quit"
        
        # Calculate center positions
        center_y = self.height // 2
        center_x = self.width // 2
        
        # Draw messages
        self.stdscr.addstr(center_y - 2, center_x - len(game_over_text) // 2, 
                          game_over_text, curses.color_pair(4) | curses.A_BOLD)
        self.stdscr.addstr(center_y, center_x - len(score_text) // 2, 
                          score_text, curses.color_pair(3))
        self.stdscr.addstr(center_y + 1, center_x - len(high_score_text) // 2, 
                          high_score_text, curses.color_pair(3))
        self.stdscr.addstr(center_y + 3, center_x - len(restart_text) // 2, 
                          restart_text)
        
        self.stdscr.refresh()
        
        # Wait for input
        while True:
            key = self.stdscr.getch()
            if key in [ord('q'), ord('Q')]:
                return False
            elif key in [ord('r'), ord('R')]:
                return True
                
    def draw_game(self):
        """Draw the complete game screen"""
        self.stdscr.clear()
        self.draw_border()
        self.draw_snake()
        self.draw_food()
        self.draw_ui()
        self.stdscr.refresh()
        
    def run(self):
        """Main game loop"""
        while True:
            self.draw_game()
            
            # Get input
            key = self.get_input()
            
            # Check for quit
            if key in [ord('q'), ord('Q')]:
                break
                
            # Check for restart
            if key in [ord('r'), ord('R')]:
                self.reset_game()
                continue
                
            # Move snake
            if not self.move_snake():
                # Game over
                if not self.game_over_screen():
                    break
                else:
                    self.reset_game()


def main(stdscr):
    """Main function to initialize and run the game"""
    # Configure curses
    curses.curs_set(0)  # Hide cursor
    stdscr.nodelay(True)  # Don't block on getch()
    stdscr.keypad(True)  # Enable special keys
    
    # Check minimum terminal size
    height, width = stdscr.getmaxyx()
    if height < 10 or width < 40:
        stdscr.addstr(0, 0, "Terminal too small! Minimum size: 40x10")
        stdscr.addstr(1, 0, f"Current size: {width}x{height}")
        stdscr.addstr(2, 0, "Press any key to exit...")
        stdscr.getch()
        return
        
    # Welcome screen
    welcome_text = "Welcome to Terminal Snake!"
    start_text = "Press any key to start..."
    center_y = height // 2
    center_x = width // 2
    
    stdscr.addstr(center_y - 1, center_x - len(welcome_text) // 2, welcome_text)
    stdscr.addstr(center_y + 1, center_x - len(start_text) // 2, start_text)
    stdscr.refresh()
    stdscr.getch()
    
    # Start game
    game = SnakeGame(stdscr)
    game.run()


if __name__ == "__main__":
    # Start the game
    curses.wrapper(main)
