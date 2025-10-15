import pygame
import time
import importlib

from src.pygame.draw_maze import draw_maze
from src.pygame.end_screen import end_screen
from src.logic.generator_prims import generate_prims
from src.logic.generator_dfs import generate_dfs
from src.logic.maze import Maze


"""Watch mode visualiser for the maze solvers.

This module provides `watch_mode`, a helper that runs a maze solver
as a generator and visualises its internal search state using pygame.
"""


def watch_mode(WIDTH, HEIGHT, ROWS, COLS, CELL_SIZE, speed, algorithm_info):
    # Initialise pygame window
    pygame.init()
    win = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Maze Game")

    # Create a new maze and generate its layout. We use Prim's algorithm
    # here as the canonical maze generation step for the visualiser.
    maze = Maze(ROWS, COLS)
    generate_prims(maze)
    
    # Dynamically import the selected solver module and retrieve the
    # generator function by name. This allows adding solvers without
    # changing the UI code.
    module_name = f"src.generator_solvers.{algorithm_info['module']}"
    solver_module = importlib.import_module(module_name)
    solver_function = getattr(solver_module, algorithm_info['function'])
    
    # Instantiate the solver generator. The generator yields intermediate
    # dictionaries describing the solver's current state.
    gen = solver_function(maze, maze.get_entrance(), maze.get_exit())
    try:
        state = next(gen)
    except StopIteration:
        # If the generator immediately completes, mark as finished.
        state = {"finished": True}

    running = True

    # Draw the static maze once first. draw_maze expects a pygame surface
    # Subsequent passes draw overlays on top.
    draw_maze(win, maze, CELL_SIZE)

    # Overlay colours chosen for readability over a dark
    # background. These are intentionally descriptive names.
    VISITED_COLOR = (50, 50, 120)  
    FRONTIER_COLOR = (255, 140, 0)   
    PATH_COLOR = (255, 255, 0)        

    # Main event: keep stepping the solver generator and
    # drawing the overlays until it reports finished or the user quits.
    while running and not state.get("finished", False):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Draw visited cells and frontier cells. Note: the solver yields
        # coordinates as (row, col) pairs, pygame rectangles use (x, y)
        # so we swap the indices when computing pixel coordinates.
        for cell in state.get("visited", []):
            pygame.draw.rect(win, VISITED_COLOR, (cell[1]*CELL_SIZE, cell[0]*CELL_SIZE, CELL_SIZE, CELL_SIZE), border_radius=3)
        for cell in state.get("frontier", []):
            pygame.draw.rect(win, FRONTIER_COLOR, (cell[1]*CELL_SIZE, cell[0]*CELL_SIZE, CELL_SIZE, CELL_SIZE), border_radius=8)

        # Flip the display to present the overlay, then pause briefly so
        # the user can observe the solver's progress.
        pygame.display.flip()
        time.sleep(speed)

        # Advance the solver generator to get the next state. If the
        # generator stops, exit the loop and proceed to draw the final
        # path (if any).
        try:
            state = next(gen)
        except StopIteration:
            break

    # If the solver produced a final path draw it so the user can see
    # the complete solution. 
    if state.get("path"):
        for cell in state["path"]:
            pygame.draw.rect(win, PATH_COLOR, (cell[1]*CELL_SIZE, cell[0]*CELL_SIZE, CELL_SIZE, CELL_SIZE))
        pygame.display.flip()

        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    waiting = False
                if event.type == pygame.KEYDOWN:
                    if event.key in (pygame.K_ESCAPE, pygame.K_SPACE):
                        waiting = False
            time.sleep(0.1)

