import pygame
import sys
from src.pygame.draw_text import draw_text

pygame.init()
pygame.font.init()

# Dark theme colors
BG_COLOR = (18, 18, 30)
TEXT_COLOR = (240, 240, 255)
BUTTON_COLOR = (30, 215, 96)
BUTTON_TEXT_COLOR = (18, 18, 30)
BORDER_COLOR = (0, 210, 255)
SELECTED_COLOR = (255, 140, 0)

def race_selection_screen(WIDTH, HEIGHT, screen):
    """
    Selection screen for algorithm and speed only
    """
    title_font = pygame.font.Font(None, 48)
    button_font = pygame.font.Font(None, 32)
    small_font = pygame.font.Font(None, 24)
    
    # Algorithm options
    algorithms = [
        {"name": "BFS", "display": "Breadth-First Search", "module": "bfs_solver", "function": "bfs_solver_generator", "time_function": "bfs_solve"},
        {"name": "DFS", "display": "Depth-First Search", "module": "dfs_solver", "function": "dfs_solver_generator", "time_function": "dfs_solve"},
        {"name": "A*", "display": "A* Search", "module": "Astar_solver", "function": "astar_solver_generator", "time_function": "astar_solve"},
        {"name": "Greedy", "display": "Greedy Best-First", "module": "greedy_best_first_solver", "function": "greedy_best_first_generator", "time_function": "greedy_best_first_solve"},
        {"name": "Wall", "display": "Wall Follower", "module": "wall_follower_solver", "function": "wall_follower_generator", "time_function": "wall_follower_solve"},
        {"name": "Random", "display": "Random Walk", "module": "random_walk_solver", "function": "random_walk_with_backtrack_generator", "time_function": "random_walk_with_backtrack_solve"}
    ]
    
    # Speed options (faster across the board)
    speeds = [
        {"name": "Slow", "value": 0.05},
        {"name": "Normal", "value": 0.02},
        {"name": "Fast", "value": 0.01},
        {"name": "Very Fast", "value": 0}
    ]
    
    # Selected algorithms (up to 4)
    selected_algorithms = [True, False, False, False, False, False]  # Default to BFS only
    selected_speed = 2      # Default to Normal
    max_selections = 4
    
    # Button layout
    algo_start_y = HEIGHT // 6
    speed_start_y = HEIGHT // 6 + 320  # Increased from 280 to add more space
    button_height = 35
    button_spacing = 5
    
    start_button = pygame.Rect(WIDTH//2 - 100, HEIGHT - 80, 200, 50)
    
    while True:
        screen.fill(BG_COLOR)
        
        draw_text("Race Mode Settings", title_font, TEXT_COLOR, screen, WIDTH//2, 50)
        
        # Algorithm selection
        selected_count = sum(selected_algorithms)
        algo_text = f"Select Algorithms (up to {max_selections}): {selected_count} selected"
        draw_text(algo_text, button_font, TEXT_COLOR, screen, WIDTH//2, algo_start_y - 30)
        
        for i, algo in enumerate(algorithms):
            y_pos = algo_start_y + i * (button_height + button_spacing)
            rect = pygame.Rect(WIDTH//2 - 150, y_pos, 300, button_height)
            checkbox_rect = pygame.Rect(WIDTH//2 - 140, y_pos + 8, 20, 20)
            
            # Color based on selection
            color = SELECTED_COLOR if selected_algorithms[i] else BUTTON_COLOR
            border_color = TEXT_COLOR if selected_algorithms[i] else BORDER_COLOR
            
            pygame.draw.rect(screen, color, rect, border_radius=8)
            pygame.draw.rect(screen, border_color, rect, width=2, border_radius=8)
            
            # Draw checkbox
            pygame.draw.rect(screen, (255, 255, 255), checkbox_rect, border_radius=3)
            pygame.draw.rect(screen, (0, 0, 0), checkbox_rect, width=2, border_radius=3)
            if selected_algorithms[i]:
                # Draw checkmark
                pygame.draw.line(screen, (0, 0, 0), 
                               (checkbox_rect.left + 4, checkbox_rect.centery),
                               (checkbox_rect.centerx, checkbox_rect.bottom - 6), 2)
                pygame.draw.line(screen, (0, 0, 0),
                               (checkbox_rect.centerx, checkbox_rect.bottom - 6),
                               (checkbox_rect.right - 4, checkbox_rect.top + 4), 2)
            
            text_surface = small_font.render(algo["display"], True, BUTTON_TEXT_COLOR)
            text_x = checkbox_rect.right + 10
            screen.blit(text_surface, (text_x, rect.centery - text_surface.get_height()//2))
        
        # Speed selection
        draw_text("Select Speed:", button_font, TEXT_COLOR, screen, WIDTH//2, speed_start_y - 30)
        for i, speed in enumerate(speeds):
            y_pos = speed_start_y + i * (button_height + button_spacing)
            rect = pygame.Rect(WIDTH//2 - 150, y_pos, 300, button_height)
            
            color = SELECTED_COLOR if i == selected_speed else BUTTON_COLOR
            border_color = TEXT_COLOR if i == selected_speed else BORDER_COLOR
            
            pygame.draw.rect(screen, color, rect, border_radius=8)
            pygame.draw.rect(screen, border_color, rect, width=2, border_radius=8)
            draw_text(speed["name"], small_font, BUTTON_TEXT_COLOR, screen, rect.centerx, rect.centery)
        

        
        # Start button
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
                        if selected_algorithms[i]:
                            # Deselect if already selected
                            selected_algorithms[i] = False
                        elif sum(selected_algorithms) < max_selections:
                            # Select if under limit
                            selected_algorithms[i] = True
                
                # Check speed buttons
                for i, speed in enumerate(speeds):
                    y_pos = speed_start_y + i * (button_height + button_spacing)
                    rect = pygame.Rect(WIDTH//2 - 150, y_pos, 300, button_height)
                    if rect.collidepoint(mouse_pos):
                        selected_speed = i
                
                # Check start button
                if start_button.collidepoint(mouse_pos):
                    if sum(selected_algorithms) > 0:  # At least one algorithm selected
                        selected_algos = [algorithms[i] for i, selected in enumerate(selected_algorithms) if selected]
                        return {
                            "algorithms": selected_algos,
                            "speed": speeds[selected_speed]["value"]
                        }
            
            # Keyboard shortcuts
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return None  # Go back to main menu
                elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                    if sum(selected_algorithms) > 0:  # At least one algorithm selected
                        selected_algos = [algorithms[i] for i, selected in enumerate(selected_algorithms) if selected]
                        return {
                            "algorithms": selected_algos,
                            "speed": speeds[selected_speed]["value"]
                        }