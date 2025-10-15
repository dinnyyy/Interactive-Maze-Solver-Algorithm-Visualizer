from src.performance_solvers.Astar_solver import astar_solve
from src.performance_solvers.bfs_solver import bfs_solve
from src.performance_solvers.dfs_solver import dfs_solve
from src.performance_solvers.greedy_best_first_solver import greedy_best_first_solve
from src.performance_solvers.wall_follower_solver import wall_follower_solve
def get_solver(name):
    
    solvers = {
        "DFS": dfs_solve,
        "BFS": bfs_solve,
        "astar": astar_solve,
        "GreedyBestFirst": greedy_best_first_solve,
        "WallFollower": wall_follower_solve,
    }
    return solvers[name]