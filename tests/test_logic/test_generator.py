"""Test generator module"""
import unittest
from src.logic.maze import Maze
from src.logic.generator_prims import generate_prims


class TestGenerator(unittest.TestCase):
    """Test generator class"""
    def setUp(self):
        self.maze = Maze(5, 5)
        self.rows = 5
        self.cols = 5
    
    def test_maze_randomness(self):
        """Test that two generated mazes of the same size are not identical (randomness)."""
        maze1 = Maze(5, 5)
        maze2 = Maze(5, 5)
        generate_prims(maze1)
        generate_prims(maze2)
        self.assertNotEqual(maze1.grid, maze2.grid, "Two generated mazes should not be identical.")

    def test_generated_maze_solvable(self):
        """Test if the generated maze is solvable"""
        generate_prims(self.maze)
        self.assertFalse(self.maze.is_wall(self.maze.get_entrance()))
        self.assertFalse(self.maze.is_wall(self.maze.get_exit()))

    def test_path_exists_entrance_to_exit(self):
        """Test that there is a path from entrance to exit"""
        generate_prims(self.maze)
        entrance = self.maze.get_entrance()
        exit = self.maze.get_exit()
        self.assertTrue(self.is_path(self.maze, entrance, exit), "Maze should have a path from entrance to exit")

    def test_all_cells_reachable(self):
        """Test that all open cells are reachable from the entrance"""
        generate_prims(self.maze)
        entrance = self.maze.get_entrance()
        self.assertTrue(self.all_cells_reachable(self.maze, entrance), "All open cells should be reachable from entrance")

    def is_path(self, maze_obj, start, end):
        """Bfs to check if a path exists from start to end in the maze"""
        from collections import deque
        rows, cols = self.rows, self.cols
        visited = [[False for _ in range(cols)] for _ in range(rows)]
        queue = deque([start])
        visited[start[0]][start[1]] = True
        while queue:
            r, c = queue.popleft()
            if (r, c) == end:
                return True
            for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                nr, nc = r+dr, c+dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    if not visited[nr][nc] and not maze_obj.is_wall((nr, nc)):
                        visited[nr][nc] = True
                        queue.append((nr, nc))
        return False

    def all_cells_reachable(self, maze_obj, start):
        """Check that all open cells are reachable from the start cell"""
        from collections import deque
        rows, cols = self.rows, self.cols
        visited = [[False for _ in range(cols)] for _ in range(rows)]
        queue = deque([start])
        visited[start[0]][start[1]] = True
        while queue:
            r, c = queue.popleft()
            for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                nr, nc = r+dr, c+dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    if not visited[nr][nc] and not maze_obj.is_wall((nr, nc)):
                        visited[nr][nc] = True
                        queue.append((nr, nc))
        for r in range(rows):
            for c in range(cols):
                if not maze_obj.is_wall((r, c)) and not visited[r][c]:
                    return False
        return True
