import pygame
import sys
from src.pygame.draw_text import draw_text

pygame.init()
pygame.font.init()

# Dark theme colours used for the selection UI
BG_COLOR = (18, 18, 30)
TEXT_COLOR = (240, 240, 255)
BUTTON_COLOR = (30, 215, 96)
BUTTON_TEXT_COLOR = (18, 18, 30)
BORDER_COLOR = (0, 210, 255)
SELECTED_COLOR = (255, 140, 0)


"""Watch mode selection screen.

This module renders a simple menu that lets the user pick a solver
algorithm and an animation speed. It returns a dictionary containing
the chosen algorithm spec and a numeric speed value.
"""


def watch_selection_screen(WIDTH, HEIGHT, screen):
    title_font = pygame.font.Font(None, 48)
    button_font = pygame.font.Font(None, 32)
    small_font = pygame.font.Font(None, 24)
    
    # Algorithm options: each entry describes the module and generator
    # function name that `watch_mode` expects to import and call. Keep
    # these in a structure so the UI code can be data-driven.
    algorithms = [
        {"name": "BFS", "display": "Breadth-First Search", "module": "bfs_solver", "function": "bfs_solver_generator"},
        {"name": "DFS", "display": "Depth-First Search", "module": "dfs_solver", "function": "dfs_solver_generator"},
        {"name": "A*", "display": "A* Search", "module": "Astar_solver", "function": "astar_solver_generator"},
        {"name": "Greedy", "display": "Greedy Best-First", "module": "greedy_best_first_solver", "function": "greedy_best_first_generator"},
        {"name": "Wall", "display": "Wall Follower", "module": "wall_follower_solver", "function": "wall_follower_generator"},
        {"name": "Random", "display": "Random Walk", "module": "random_walk_solver", "function": "random_walk_with_backtrack_generator"}
    ]
    
    # Speed options: the 'value' field is used directly as the sleep
    # duration between visualiser steps.
    speeds = [
        {"name": "Very Slow", "value": 0.5},
        {"name": "Slow", "value": 0.2},
        {"name": "Normal", "value": 0.1},
        {"name": "Fast", "value": 0.05},
        {"name": "Very Fast", "value": 0.01}
    ]
    
    # Default selections 
    selected_algorithm = 0  # Default to BFS
    selected_speed = 2      # Default to Normal
    
    # Layout configuration for the buttons
    algo_start_y = HEIGHT // 6
    speed_start_y = HEIGHT // 6 + 320  # Increased spacing to avoid overlap
    button_height = 35
    button_spacing = 5
    
    start_button = pygame.Rect(WIDTH//2 - 100, HEIGHT - 80, 200, 50)
    
    while True:
        screen.fill(BG_COLOR)
        
        # Title
        draw_text("Watch Mode Settings", title_font, TEXT_COLOR, screen, WIDTH//2, 50)
        
        # Algorithm selection area. Each algorithm is rendered as a
        # rounded rectangle
        draw_text("Select Algorithm:", button_font, TEXT_COLOR, screen, WIDTH//2, algo_start_y - 30)
        for i, algo in enumerate(algorithms):
            y_pos = algo_start_y + i * (button_height + button_spacing)
            rect = pygame.Rect(WIDTH//2 - 150, y_pos, 300, button_height)
            
            # Color based on selection
            color = SELECTED_COLOR if i == selected_algorithm else BUTTON_COLOR
            border_color = TEXT_COLOR if i == selected_algorithm else BORDER_COLOR
            
            pygame.draw.rect(screen, color, rect, border_radius=8)
            pygame.draw.rect(screen, border_color, rect, width=2, border_radius=8)
            draw_text(algo["display"], small_font, BUTTON_TEXT_COLOR, screen, rect.centerx, rect.centery)
        
        # Speed selection area (similar design to algorithms)
        draw_text("Select Speed:", button_font, TEXT_COLOR, screen, WIDTH//2, speed_start_y - 30)
        for i, speed in enumerate(speeds):
            y_pos = speed_start_y + i * (button_height + button_spacing)
            rect = pygame.Rect(WIDTH//2 - 150, y_pos, 300, button_height)
            
            color = SELECTED_COLOR if i == selected_speed else BUTTON_COLOR
            border_color = TEXT_COLOR if i == selected_speed else BORDER_COLOR
            
            pygame.draw.rect(screen, color, rect, border_radius=8)
            pygame.draw.rect(screen, border_color, rect, width=2, border_radius=8)
            draw_text(speed["name"], small_font, BUTTON_TEXT_COLOR, screen, rect.centerx, rect.centery)
        
        
        # Start button when pressed we return the selected algorithm
        # and the numeric speed value to the caller
        pygame.draw.rect(screen, BUTTON_COLOR, start_button, border_radius=12)
        pygame.draw.rect(screen, BORDER_COLOR, start_button, width=4, border_radius=12)
        draw_text("NEXT", button_font, BUTTON_TEXT_COLOR, screen, start_button.centerx, start_button.centery)
        
        pygame.display.flip()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_pos = pygame.mouse.get_pos()
                
                # Check algorithm buttons
                for i, algo in enumerate(algorithms):
                    y_pos = algo_start_y + i * (button_height + button_spacing)
                    rect = pygame.Rect(WIDTH//2 - 150, y_pos, 300, button_height)
                    if rect.collidepoint(mouse_pos):
                        selected_algorithm = i
                
                # Check speed buttons
                for i, speed in enumerate(speeds):
                    y_pos = speed_start_y + i * (button_height + button_spacing)
                    rect = pygame.Rect(WIDTH//2 - 150, y_pos, 300, button_height)
                    if rect.collidepoint(mouse_pos):
                        selected_speed = i
                
                # Check start button
                if start_button.collidepoint(mouse_pos):
                    return {
                        "algorithm": algorithms[selected_algorithm],
                        "speed": speeds[selected_speed]["value"]
                    }
            
            # Keyboard shortcuts
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return None  # Go back to main menu
                elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                    return {
                        "algorithm": algorithms[selected_algorithm],
                        "speed": speeds[selected_speed]["value"]
                    }