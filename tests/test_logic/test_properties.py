import pytest
from hypothesis import given, strategies as st, assume
import numpy as np
from src.logic.generator_prims import generate_prims
from src.logic.maze import Maze
from tests.test_logic.solver_for_testing import bfs_solver


"""Property-based tests for maze generation 

These tests use Hypothesis to exercise a range of mazes
and check high-level invariants"""


class TestMazeSolverProperties:
   
    odd_rows = st.integers(min_value=3, max_value=21).filter(lambda x: x % 2 == 1)
    odd_cols = st.integers(min_value=3, max_value=21).filter(lambda x: x % 2 == 1)

    @given(
        rows=odd_rows,
        cols=odd_cols
    )
    def test_entrance_and_exit_in_bounds(self, rows, cols):
        """Entrance and exit should be valid coordinates inside the maze.
        """
        maze = Maze(rows, cols)
        entrance = maze.get_entrance()
        exit = maze.get_exit()
        assert maze.is_in_bounds(entrance)
        assert maze.is_in_bounds(exit)

    @given(
        rows=odd_rows,
        cols=odd_cols,
        r=st.integers(min_value=0, max_value=20),
        c=st.integers(min_value=0, max_value=20)
    )
    def test_set_path_and_is_wall_consistency(self, rows, cols, r, c):
        """Setting a position to path should make `is_wall` return False.

        We use assume to ensure Hypothesis only tests coordinates within
        the current maze size.
        """
        assume(r < rows and c < cols)
        maze = Maze(rows, cols)
        maze.set_path((r, c))
        assert not maze.is_wall((r, c))

    @given(
        rows=odd_rows,
        cols=odd_cols,
        r=st.integers(min_value=0, max_value=20),
        c=st.integers(min_value=0, max_value=20)
    )
    def test_get_neighbours_are_valid(self, rows, cols, r, c):
        """Neighbours returned by `get_neighbours` should be inbounds
        and not walls
        """
        assume(r < rows and c < cols)
        maze = Maze(rows, cols)
        maze.set_path((r, c))
        for n in maze.get_neighbours((r, c)):
            assert maze.is_in_bounds(n)
            assert not maze.is_wall(n)

    @given(rows=odd_rows, cols=odd_cols)
    def test_valid_paths(self, rows, cols):
        """After generating a maze the BFS should find a path between
        the entrance and exit in a perfect maze
        """
        maze = Maze(rows, cols)
        generate_prims(maze)
        path = bfs_solver(maze, maze.get_entrance(), maze.get_exit())
        assert path

    @given(rows=odd_rows, cols=odd_cols)
    def test_maze_randomness(self, rows, cols):
        """Two runs of the generator on the same size should usually
        produce different grids
        """
        maze1 = Maze(rows, cols)
        maze2 = Maze(rows, cols)
        generate_prims(maze1)
        generate_prims(maze2)
        # Compare the grid representations
        assert maze1.grid != maze2.grid, "Mazes generated with the same size should differ"

    @given(rows=odd_rows, cols=odd_cols)
    def test_full_reachability(self, rows, cols):
        """All path cells (non-walls) should be reachable from the
        entrance in a perfect maze. We perform a BFS over the maze's
        connectivity and compare the visited set to all non-wall cells.
        """
        maze = Maze(rows, cols)
        generate_prims(maze)
        entrance = maze.get_entrance()
        # BFS to find all reachable path cells from entrance
        visited = set()
        queue = [entrance]
        while queue:
            pos = queue.pop(0)
            if pos in visited:
                continue
            visited.add(pos)
            for n in maze.get_neighbours(pos):
                if n not in visited:
                    queue.append(n)
        # Collect all path cells
        path_cells = set((r, c) for r in range(rows) for c in range(cols) if not maze.is_wall((r, c)))
        assert path_cells == visited, "Not all path cells are reachable from the entrance."

    @given(rows=odd_rows, cols=odd_cols)
    def test_invariance_under_transposition(self, rows, cols):
        """A loose invariance: if we transpose the grid and swap rows/cols
        the maze should still have valid entrance/exit and a path.

        This checks that the maze data structure is reasonably portable
        when dimensions are exchanged
        """
        maze = Maze(rows, cols)
        generate_prims(maze)
        # Transpose the grid
        transposed_grid = [list(row) for row in zip(*maze.grid)]
        transposed_maze = Maze(cols, rows)
        transposed_maze.grid = transposed_grid
        # Adjust entrance and exit for transposed maze
        transposed_maze.entrance = (maze.entrance[1], maze.entrance[0])
        transposed_maze.exit = (maze.exit[1], maze.exit[0])

        assert transposed_maze.is_in_bounds(transposed_maze.get_entrance())
        assert transposed_maze.is_in_bounds(transposed_maze.get_exit())

        path = bfs_solver(transposed_maze, transposed_maze.get_entrance(), transposed_maze.get_exit())
        assert path

    @given(rows=odd_rows, cols=odd_cols)
    def test_wall_path_ratio(self, rows, cols):
        """Check the rough ratio of path-to-wall cells in a generated
        maze. A "perfect" maze typically has a majority of walls but a
        reasonable fraction of paths and this test asserts a loose bound.
        """
        maze = Maze(rows, cols)
        generate_prims(maze)
        total_cells = rows * cols
        path_cells = sum(1 for r in range(rows) for c in range(cols) if not maze.is_wall((r, c)))
        min_ratio = 1/3
        max_ratio = 4/5
        ratio = path_cells / total_cells
        assert min_ratio < ratio < max_ratio, f"Path cell ratio {ratio:.2f} out of expected range for a perfect maze."

    @given(rows=odd_rows, cols=odd_cols)
    def test_no_isolated_path_cells(self, rows, cols):
        """Ensure no path cell (except entrance/exit) is isolated. i.e.
        every path cell should have at least one adjacent path neighbor.
        This prevents single cell islands.
        """
        maze = Maze(rows, cols)
        generate_prims(maze)
        entrance = maze.get_entrance()
        exit = maze.get_exit()
        for r in range(rows):
            for c in range(cols):
                pos = (r, c)
                if not maze.is_wall(pos) and pos != entrance and pos != exit:
                    has_path_neighbor = False
                    # Check up
                    if r > 0:
                        if not maze.is_wall((r-1, c)):
                            has_path_neighbor = True
                    # Check down
                    if r < rows - 1:
                        if not maze.is_wall((r+1, c)):
                            has_path_neighbor = True
                    # Check left
                    if c > 0:
                        if not maze.is_wall((r, c-1)):
                            has_path_neighbor = True
                    # Check right
                    if c < cols - 1:
                        if not maze.is_wall((r, c+1)):
                            has_path_neighbor = True
                    assert has_path_neighbor, f"Path cell {pos} is isolated."