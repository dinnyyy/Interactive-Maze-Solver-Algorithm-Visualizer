
import pygame


# Dark theme colors (matching end screen)
BG_COLOR = (18, 18, 30)
WALL_COLOR = (2, 2, 6)            # Even darker for walls
PATH_COLOR = (30, 215, 96)        # Neon green
EXIT_COLOR = (255, 56, 100)       # Neon pink/red
PLAYER_COLOR = (0, 210, 255)      # Neon blue/cyan
GRID_COLOR = (25, 25, 35)  # Darker grid color

def draw_maze(win, maze, CELL_SIZE, player=None, update_display=True):
    win.fill(BG_COLOR)
    for r in range(maze.rows):
        for c in range(maze.cols):
            rect = (c*CELL_SIZE, r*CELL_SIZE, CELL_SIZE, CELL_SIZE)
            if maze.is_wall((r, c)):
                pygame.draw.rect(win, GRID_COLOR, rect, width=1)  # No border_radius solid dark
            else:
                # Draw subtle grid for open cells
                pygame.draw.rect(win, WALL_COLOR, rect)

                

    # draw exit
    er, ec = maze.get_exit()
    pygame.draw.rect(
        win,
        EXIT_COLOR,
        (ec*CELL_SIZE, er*CELL_SIZE, CELL_SIZE, CELL_SIZE),
        border_radius=10
    )

    # draw player
    if player:
        pr, pc = player.get_position()
        pygame.draw.rect(
            win,
            PLAYER_COLOR,
            (pc*CELL_SIZE, pr*CELL_SIZE, CELL_SIZE, CELL_SIZE),
            border_radius=10
        )
    if update_display:
        pygame.display.update()
