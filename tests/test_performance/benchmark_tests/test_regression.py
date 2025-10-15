import pytest
from src.logic.maze import Maze
from src.logic.generator_prims import generate_prims
from src.performance_solvers.Astar_solver import astar_solve
from src.performance_solvers.bfs_solver import bfs_solve
from src.performance_solvers.dfs_solver import dfs_solve
from src.performance_solvers.greedy_best_first_solver import greedy_best_first_solve
from src.performance_solvers.wall_follower_solver import wall_follower_solve

algorithms = [
    ("Astar", astar_solve),
    ("BFS", bfs_solve),
    ("DFS", dfs_solve),
    ("GreedyBestFirst", greedy_best_first_solve),
    ("WallFollower", wall_follower_solve)
]

maze_sizes = [11, 21, 41, 81, 101, 121, 151]  

@pytest.mark.parametrize("maze_size", maze_sizes)
@pytest.mark.parametrize("algo_name,algo_func", algorithms)
def test_solver_benchmark(benchmark, maze_size, algo_name, algo_func):
    """Benchmark multiple algorithms on multiple maze sizes."""
    maze = Maze(maze_size, maze_size)
    generate_prims(maze)
    
    result = benchmark(algo_func, maze)
    assert result is not None

# For saving baseline
# $env:PYTHONPATH = "."; pytest tests/test_performance/test_regression.py --benchmark-save=baseline

# For comparing baseline
# $env:PYTHONPATH = "."; pytest tests/test_performance/test_regression.py --benchmark-compare=baseline
