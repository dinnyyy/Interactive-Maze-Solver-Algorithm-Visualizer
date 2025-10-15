import pygame
import time
import importlib
import math
import os
os.environ['SDL_VIDEO_CENTERED'] = '1'

from src.screens.results_screen import results_screen
from src.pygame.draw_maze import draw_maze
from src.logic.generator_prims import generate_prims
from src.logic.maze import Maze


def race_mode(selected_algorithms, speed, maze_rows, maze_cols):
    """
    Race mode that displays multiple algorithms competing side by side
    """
    pygame.init()
    
    # Calculate optimal screen layout based on number of algorithms
    num_algorithms = len(selected_algorithms)
    
    max_width = 1500  
    max_height = 1000  
    
    # Determine screen layout - use more of available screen space
    if num_algorithms == 1:
        layout_cols, layout_rows = 1, 1
        screen_width = min(int(max_width * 0.8), max_width)  # Use 80% of available width or max
        screen_height = min(int(max_height * 0.8), max_height)
    elif num_algorithms == 2:
        layout_cols, layout_rows = 2, 1  # Side by side
        screen_width = min(int(max_width * 0.95), max_width)  # Use 95% of available width
        screen_height = min(int(max_height * 0.8), max_height)
    elif num_algorithms == 3:
        layout_cols, layout_rows = 2, 2  # 2x2 grid (4 quadrants, 3 used)
        screen_width = min(int(max_width * 0.9), max_width)   # Use 90% of available space
        screen_height = min(int(max_height * 0.9), max_height)
    else:  # 4 algorithms
        layout_cols, layout_rows = 2, 2  # 2x2 grid
        screen_width = min(int(max_width * 0.9), max_width)   # Use 90% of available space
        screen_height = min(int(max_height * 0.9), max_height)
    
    # Calculate maze display size for each quadrant
    quadrant_width = screen_width // layout_cols
    quadrant_height = screen_height // layout_rows
    
    # Calculate optimal cell size to fit maze in each quadrant
    padding = 50  # Space for labels and borders
    available_width = quadrant_width - padding
    available_height = quadrant_height - padding
    
    max_cell_size_width = available_width // maze_cols
    max_cell_size_height = available_height // maze_rows
    cell_size = min(max_cell_size_width, max_cell_size_height, 25)  # Cap at 25px
    
    # Calculate actual maze dimensions
    maze_width = maze_cols * cell_size
    maze_height = maze_rows * cell_size

    # Center the window on screen
    os.environ['SDL_WINDOW_CENTERED'] = '1'
    
    # Create screen
    screen = pygame.display.set_mode((screen_width, screen_height))
    pygame.display.set_caption("Algorithm Race Mode")
    
    # Colors
    BG_COLOR = (18, 18, 30)
    TEXT_COLOR = (240, 240, 255)
    BORDER_COLOR = (0, 210, 255)
    BUTTON_COLOR = (30, 215, 96)     
    BUTTON_TEXT_COLOR = (18, 18, 30)
    
    # Algorithm colors for visualization
    ALGORITHM_COLORS = [
        {"visited": (50, 50, 120), "frontier": (255, 140, 0), "path": (255, 255, 0)},     # Blue/Orange/Yellow
        {"visited": (120, 50, 50), "frontier": (255, 0, 140), "path": (0, 255, 255)},     # Red/Pink/Cyan
        {"visited": (50, 120, 50), "frontier": (140, 255, 0), "path": (255, 0, 255)},     # Green/Lime/Magenta
        {"visited": (120, 50, 120), "frontier": (0, 140, 255), "path": (255, 255, 0)}     # Purple/Blue/Yellow
    ]
    
    # Create ONE maze that all algorithms will solve
    shared_maze = Maze(maze_rows, maze_cols)
    generate_prims(shared_maze)

    # Fonts
    font = pygame.font.Font(None, 36)
    small_font = pygame.font.Font(None, 24)
    button_font = pygame.font.Font(None, 32)

    screen.fill(BG_COLOR)        
    message_surface = font.render("Generating the race.", True, TEXT_COLOR)
    title_x = (screen_width - message_surface.get_width()) // 2
    title_y = (screen_height - message_surface.get_height()) // 2
    screen.blit(message_surface, (title_x, title_y))
    pygame.display.flip()
    time.sleep(1.25)
    # Create generators for each algorithm using the same maze
    race_data = []
    for i, algo_info in enumerate(selected_algorithms):
        
        # Import and create generator using the shared maze
        module_name = f"src.generator_solvers.{algo_info['module']}"
        solver_module = importlib.import_module(module_name)
        solver_function = getattr(solver_module, algo_info['function'])
        generator = solver_function(shared_maze, shared_maze.get_entrance(), shared_maze.get_exit())
        time_module_name = f"src.performance_solvers.{algo_info['module']}"
        time_module= importlib.import_module(time_module_name)
        time_function = getattr(time_module, algo_info['time_function'])
        # Calculate position for this algorithm's display
        col = i % layout_cols
        row = i // layout_cols
        x_offset = col * quadrant_width + (quadrant_width - maze_width) // 2
        y_offset = row * quadrant_height + (quadrant_height - maze_height) // 2 + 30  # +30 for title space

        time_completed = time_function(shared_maze) *1000
        
        
        race_data.append({
            "algorithm": algo_info,
            "maze": shared_maze,
            "generator": generator,
            "state": None,
            "finished": False,
            "x_offset": x_offset,
            "y_offset": y_offset,
            "colors": ALGORITHM_COLORS[i % len(ALGORITHM_COLORS)],
            "surface": pygame.Surface((maze_width, maze_height)),
            "final_path": None,
            "time_completed": time_completed
        })
    
    # Initialize first states
    for data in race_data:
        try:
            data["state"] = next(data["generator"])
            # Check if algorithm finished immediately
            if data["state"].get("finished", False):
                data["finished"] = True
                if data["state"].get("path"):
                    data["final_path"] = data["state"]["path"]
        except StopIteration:
            data["state"] = {"finished": True}
            data["finished"] = True
        except Exception:
            data["state"] = {"finished": True}
            data["finished"] = True
    
    # View Results button in top middle 
    button_width = 180
    next_button_rect = pygame.Rect((screen_width - button_width) // 2, 20, button_width, 40)
    
    running = True
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
        
        # Clear screen
        screen.fill(BG_COLOR)
        
        # Update and draw each algorithm
        all_finished = True
        for data in race_data:
            # Draw maze on individual surface using watch mode style
            draw_maze(data["surface"], data["maze"], cell_size, player=None, update_display=False)
            
            if not data["finished"]:
                all_finished = False
                
                # Draw algorithm visualization for active algorithms
                state = data["state"]
                if state:
                    # Draw visited cells with watch mode style
                    for cell in state.get("visited", []):
                        pygame.draw.rect(data["surface"], data["colors"]["visited"], 
                                       (cell[1]*cell_size, cell[0]*cell_size, cell_size, cell_size), 
                                       border_radius=3)
                    
                    # Draw frontier cells with watch mode style
                    for cell in state.get("frontier", []):
                        pygame.draw.rect(data["surface"], data["colors"]["frontier"], 
                                       (cell[1]*cell_size, cell[0]*cell_size, cell_size, cell_size), 
                                       border_radius=8)
                    
                    # Draw path if finished 
                    if state.get("path") and state.get("finished", False):
                        for cell in state["path"]:
                            pygame.draw.rect(data["surface"], (255, 255, 0), 
                                           (cell[1]*cell_size, cell[0]*cell_size, cell_size, cell_size))
                        data["finished"] = True
                        data["final_path"] = state["path"]  # Store the final path
                
                # Get next state
                if not data["finished"]:
                    try:
                        data["state"] = next(data["generator"])
                        if data["state"].get("finished", False):
                            data["finished"] = True
                            # Store the final path when algorithm finishes
                            if data["state"].get("path") and not data["final_path"]:
                                data["final_path"] = data["state"]["path"]
                    except StopIteration:
                        data["finished"] = True
                    except Exception:
                        data["finished"] = True
            else:
                # Draw final visualization for finished algorithms
                if data["state"]:
                    # Draw all visited cells with watch mode style
                    for cell in data["state"].get("visited", []):
                        pygame.draw.rect(data["surface"], data["colors"]["visited"], 
                                       (cell[1]*cell_size, cell[0]*cell_size, cell_size, cell_size), 
                                       border_radius=3)
                    
                    # Draw the final path prominently on top
                    if data["final_path"]:
                        for cell in data["final_path"]:
                            # Draw path cell in yellow
                            pygame.draw.rect(data["surface"], (255, 255, 0), 
                                           (cell[1]*cell_size, cell[0]*cell_size, cell_size, cell_size))
            
            # Draw algorithm surface to main screen
            screen.blit(data["surface"], (data["x_offset"], data["y_offset"]))
            
            # Draw algorithm name and status
            title_color = (0, 255, 0) if data["finished"] else TEXT_COLOR
            title_text = data["algorithm"]["display"]
            
            title_surface = font.render(title_text, True, title_color)
            title_x = data["x_offset"] + (maze_width - title_surface.get_width()) // 2
            title_y = data["y_offset"] - 35
            screen.blit(title_surface, (title_x, title_y))
            
            # Draw border around each quadrant
            border_rect = pygame.Rect(data["x_offset"] - 5, data["y_offset"] - 5, 
                                    maze_width + 10, maze_height + 10)
            border_color = (0, 255, 0) if data["finished"] else BORDER_COLOR
            pygame.draw.rect(screen, border_color, border_rect, width=3, border_radius=8)
        
        # Draw View Results button only when all algorithms are finished
        if all_finished:
            pygame.draw.rect(screen, BUTTON_COLOR, next_button_rect, border_radius=8)
            pygame.draw.rect(screen, BORDER_COLOR, next_button_rect, width=2, border_radius=8)
            
            next_text = button_font.render("View Results", True, BUTTON_TEXT_COLOR)
            text_x = next_button_rect.centerx - next_text.get_width() // 2
            text_y = next_button_rect.centery - next_text.get_height() // 2
            screen.blit(next_text, (text_x, text_y))
        
        pygame.display.flip()
        
        # Control speed
        if not all_finished:
            time.sleep(speed)
        else:
            # All finished, wait for user input
            waiting = True
            while waiting and running:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        waiting = False
                        running = False
                    elif event.type == pygame.KEYDOWN:
                        if event.key in (pygame.K_ESCAPE, pygame.K_SPACE, pygame.K_RETURN):
                            waiting = False
                            running = False
                    elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                        mouse_pos = pygame.mouse.get_pos()
                        if next_button_rect.collidepoint(mouse_pos):
                            original_width, original_height = 750, 750 
                            screen = pygame.display.set_mode((original_width, original_height))
                            choice = results_screen(original_width, original_height, screen, race_data)
                            return choice
                time.sleep(0.1)
    
    return "quit"
