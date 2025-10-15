from multiprocessing import freeze_support
from tests.test_performance.simulate_data import simulate_algorithm_parallel

def main():
    """Main function to run the simulation"""
    algorithms = ["astar", "BFS", "DFS", "GreedyBestFirst", "WallFollower"]
    max_size = 501
    min_size = 3
    n_trials = 100
    
    print(f"Starting simulation with {len(algorithms)} algorithms")
    print(f"Size range: {min_size} to {max_size}")
    print(f"Trials per size: {n_trials}")
    
    sizes = list(range(min_size, max_size + 1, 2))
    total_trials = len(algorithms) * len(sizes) * n_trials
    print(f"Total trials: {total_trials}")
    
    if total_trials > 10000:
        response = input(f"⚠️  This will run {total_trials:,} trials. This may take a very long time. Continue? (y/N): ")
        if response.lower() != 'y':
            print("Simulation cancelled.")
            return
    
    simulate_algorithm_parallel(algorithms, min_size, max_size, n_trials)

if __name__ == '__main__':
    freeze_support()  # Required for Windows multiprocessing
    main()