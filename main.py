"""
Runs pygame loop, not included in tests because isn't logic just the game interface
"""
import pygame
from src.screens.race_selection_screen import race_selection_screen
from src.pygame.watch_mode import watch_mode
from src.pygame.race_mode import race_mode
from src.screens.speed_screen import speed_screen
from src.screens.start_screen import start_screen
from src.pygame.play_mode import play_mode
from src.screens.select_maze_size_screen import select_maze_size
from src.screens.watch_selection_screen import watch_selection_screen
pygame.init()

CELL_SIZE = 50
ORIGINAL_WIDTH, ORIGINAL_HEIGHT = 15 * CELL_SIZE, 15 * CELL_SIZE
screen = pygame.display.set_mode((ORIGINAL_WIDTH, ORIGINAL_HEIGHT))

class GameState:
    """Simple state tracker for the game"""
    def __init__(self):
        self.state = "START"
    
    def transition_to(self, new_state):
        """Change to a new state"""
        self.state = new_state

game_state = GameState()

while True:
    game_state.transition_to("START")
    mode = start_screen(ORIGINAL_WIDTH, ORIGINAL_HEIGHT, screen)
    
    if mode == "Play":
        game_state.transition_to("SIZE_SELECT")
        ROWS, COLS = select_maze_size(ORIGINAL_WIDTH, ORIGINAL_HEIGHT, screen, game_state)
        
        max_cell_size_width = ORIGINAL_WIDTH // ROWS
        max_cell_size_height = ORIGINAL_HEIGHT // COLS
        optimal_cell_size = min(max_cell_size_width, max_cell_size_height)
        
        new_width = ROWS * optimal_cell_size
        new_height = COLS * optimal_cell_size
        
        game_state.transition_to("PLAY_MODE")
        choice = play_mode(new_width, new_height, ROWS, COLS, optimal_cell_size, game_state)
    elif mode == "Watch": 
        # Watch mode with algorithm and speed selection
        game_state.transition_to("WATCH_SELECT")
        watch_settings = watch_selection_screen(ORIGINAL_WIDTH, ORIGINAL_HEIGHT, screen)
        
        if watch_settings is None:
            # User pressed escape, go back to main menu
            continue
        
        # Then select maze size
        game_state.transition_to("SIZE_SELECT")
        ROWS, COLS = select_maze_size(ORIGINAL_WIDTH, ORIGINAL_HEIGHT, screen)
        
        max_cell_size_width = ORIGINAL_WIDTH // ROWS
        max_cell_size_height = ORIGINAL_HEIGHT // COLS
        optimal_cell_size = min(max_cell_size_width, max_cell_size_height)
        
        new_width = ROWS * optimal_cell_size
        new_height = COLS * optimal_cell_size
        
        game_state.transition_to("WATCH_MODE")
        choice = watch_mode(new_width, new_height, ROWS, COLS, optimal_cell_size, 
                          watch_settings["speed"], watch_settings["algorithm"])

    elif mode == "Race":
        game_state.transition_to("RACE_SELECT")
        race_settings = race_selection_screen(ORIGINAL_WIDTH, ORIGINAL_HEIGHT, screen)
        if race_settings is None:
            continue
        
        # Then select maze size
        game_state.transition_to("SIZE_SELECT")
        ROWS, COLS = select_maze_size(ORIGINAL_WIDTH, ORIGINAL_HEIGHT, screen)
        
        game_state.transition_to("RACE_MODE")
        choice = race_mode(race_settings["algorithms"], race_settings["speed"], ROWS, COLS)

    
    if choice == "restart":
        game_state.transition_to("END")
        continue
    else:
        game_state.transition_to("QUIT")
        pygame.quit()
        break