import numpy as np
import pandas as pd
from tqdm import tqdm
from src.logic.maze import Maze
from tests.stochastic_testing.bfs_path_finder import bfs_solve
from tests.stochastic_testing.rw_path_finder import random_walk_with_backtrack_solve
from src.logic.generator_prims import generate_prims

SIZES = [(11,11), (21,21), (41,41), (81,81), (161,161)]
N_RUNS = 500

records = []

# Calculate total iterations for progress bar
total_iterations = len(SIZES) * N_RUNS

with tqdm(total=total_iterations, desc="Running maze simulations") as pbar:
    for (w, h) in SIZES:
        for i in range(N_RUNS):
            # Generate a new maze for each run
            maze = Maze(w, h)
            generate_prims(maze)
            bfs_len, bfs_time = bfs_solve(maze)
            rw_len, t = random_walk_with_backtrack_solve(maze)
            
            records.append({
                "width": w,
                "height": h,
                "run": i,
                "path_length": rw_len,
                "bfs_length": bfs_len,
                "bfs_time": bfs_time,
                "time": t
            })
            
            # Update progress bar with current maze size info
            pbar.set_postfix(maze_size=f"{w}x{h}", run=f"{i+1}/{N_RUNS}")
            pbar.update(1)

df = pd.DataFrame(records)
df.to_csv(f"tests/stochastic_testing/data/{N_RUNS}_rw_data.csv")
print(f"Simulation complete! Data saved to tests/stochastic_testing/data/{N_RUNS}_rw_data.csv")
