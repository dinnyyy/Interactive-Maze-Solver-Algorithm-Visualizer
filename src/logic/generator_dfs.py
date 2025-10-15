"""Generator for maze"""
import random


def generate_dfs(maze):
    """This function generates the maze using depth first search algorithm"""
    rows, cols = maze.rows, maze.cols
    visited = [[False for _ in range(rows)] for _ in range(cols)]

    def carve(r, c):
        """Carves out a specific path for the maze"""
        visited[r][c] = True
        maze.set_path((r, c))
        directions = [(0, 2), (0, -2), (2, 0), (-2, 0)]  # move in steps of 2
        random.shuffle(directions)

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and not visited[nr][nc]:
                # clear wall between (r,c) and (nr,nc)
                wall_r, wall_c = r + dr//2, c + dc//2
                maze.set_path((wall_r, wall_c))
                maze.set_path((nr, nc))
                carve(nr, nc)

    sr, sc = maze.get_exit()
    carve(sr, sc)

    # Make sure exit is clear
    maze.set_path(maze.get_exit())
    return maze
