import pandas as pd
from tqdm import tqdm
from multiprocessing import Pool, cpu_count
from src.logic.maze import Maze
from src.logic.generator_prims import generate_prims
import tracemalloc
from tests.test_performance.get_solvers import get_solver
import gc
import time

def run_single_trial(args):
    """Run a single trial."""
    name, size, trial_num = args
    
    # Import the solver inside the worker process
    solver = get_solver(name)
    
    maze = Maze(size, size)
    generate_prims(maze)
     
    gc.collect()
    tracemalloc.start()
    
    time_ms = solver(maze)  *1000
        
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    memory_kb = peak / 1024
    
    return {
        "Name": name,
        "Speed": time_ms,
        "Memory": memory_kb,
        "Maze_size": size,
        "n_trial": trial_num
    }


def simulate_algorithm_parallel(algorithms, min_size, max_size, n):
    """Runs each algorithm sequentially but parallelizes trials within each algorithm."""
    start_time = time.time()
    
    sizes = list(range(min_size, max_size + 1, 2))
    num_workers = max(1, cpu_count() -2)
        
    # Run each algorithm one at a time
    for name in algorithms:
        print(f"\n{'='*50}")
        print(f"Running algorithm: {name}")
        print(f"{'='*50}")
        
        # Create all tasks for this algorithm
        tasks = []
        for size in sizes:
            for i in range(n):
                tasks.append((name, size, i))
        
        print(f"Running {len(tasks)} trials on {num_workers} workers...")
        
        # Run all trials for this algorithm in parallel with progress bar
        with Pool(processes=num_workers) as pool:
            results = list(tqdm(
                pool.imap_unordered(run_single_trial, tasks),
                total=len(tasks),
                desc=f"{name} progress"
            ))
        
        # Convert to DataFrame and save immediately
        df = pd.DataFrame(results)
        csv_path = f"tests/test_performance/data/{name}_{n}trials_{max_size}size_results.csv"
        df.to_csv(csv_path, index=False)
        print(f"✓ Saved results to {csv_path}")
    
    # Print total time at the end
    total_time = time.time() - start_time
    total_hours = total_time / 3600
    print(f"\nTotal simulation time: {total_hours:.2f} hours")
        
      