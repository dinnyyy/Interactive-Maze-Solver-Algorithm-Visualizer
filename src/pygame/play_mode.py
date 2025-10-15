import pygame

from src.pygame.draw_maze import draw_maze
from src.pygame.end_screen import end_screen
from src.logic.generator_prims import generate_prims
from src.logic.maze import Maze
from src.logic.player import Player

def play_mode(WIDTH, HEIGHT, ROWS, COLS, CELL_SIZE, game_state=None):
    pygame.init()
    # Disable key repeat so one tap = one KEYDOWN event
    pygame.key.set_repeat()  
    win = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Maze Game")

    maze = Maze(ROWS, COLS)
    generate_prims(maze)
    player = Player(maze.entrance)

    clock, running = pygame.time.Clock(), True
    # Movement rate limiting (milliseconds)
    MOVE_COOLDOWN_MS = 180
    last_move_time_ms = 0
    while running:
        clock.tick(30)
        draw_maze(win, maze, CELL_SIZE, player)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                now_ms = pygame.time.get_ticks()
                if now_ms - last_move_time_ms < MOVE_COOLDOWN_MS:
                    # We still allow held-key processing below; skip immediate move
                    pass
                else:
                    if event.key == pygame.K_UP:
                        player.move("UP", maze)
                        last_move_time_ms = now_ms
                    elif event.key == pygame.K_DOWN:
                        player.move("DOWN", maze)
                        last_move_time_ms = now_ms
                    elif event.key == pygame.K_LEFT:
                        player.move("LEFT", maze)
                        last_move_time_ms = now_ms
                    elif event.key == pygame.K_RIGHT:
                        player.move("RIGHT", maze)
                        last_move_time_ms = now_ms

        # Handle held keys at a slower fixed rate
        now_ms = pygame.time.get_ticks()
        if now_ms - last_move_time_ms >= MOVE_COOLDOWN_MS:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_UP]:
                player.move("UP", maze)
                last_move_time_ms = now_ms
            elif keys[pygame.K_DOWN]:
                player.move("DOWN", maze)
                last_move_time_ms = now_ms
            elif keys[pygame.K_LEFT]:
                player.move("LEFT", maze)
                last_move_time_ms = now_ms
            elif keys[pygame.K_RIGHT]:
                player.move("RIGHT", maze)
                last_move_time_ms = now_ms

        if player.position == maze.exit:
            if game_state:
                game_state.transition_to("END")
            choice = end_screen(WIDTH, HEIGHT, win)
            return choice

    if game_state:
        game_state.transition_to("QUIT")
    return "quit"