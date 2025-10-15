import pandas as pd
from tests.test_performance.plot_results import plot_results

astar_df = pd.read_csv("tests/test_performance/data/astar_100trials_501size_results.csv")
BFS_df = pd.read_csv("tests/test_performance/data/BFS_100trials_501size_results.csv")
DFS_df = pd.read_csv("tests/test_performance/data/DFS_100trials_501size_results.csv")
Greedy_df = pd.read_csv("tests/test_performance/data/GreedyBestFirst_100trials_501size_results.csv")
WallFollower_df = pd.read_csv("tests/test_performance/data/WallFollower_100trials_501size_results.csv")

dfs = [astar_df, BFS_df, DFS_df, Greedy_df, WallFollower_df]
df = pd.concat(dfs, ignore_index=True)
df = df[df['Speed'] <= 20000]
print("Columns in CSV:", df.columns.tolist())
print("First few rows:")
print(df.head())

if 'Speed' in df.columns and 'Memory' in df.columns:
    df_avg = df.groupby(["Name", "Maze_size"], as_index=False)[["Speed", "Memory"]].mean()
    plot_results(df_avg)
else:
    print("Error: Expected columns 'Speed' and 'Memory' not found in CSV")
    print("Available columns:", df.columns.tolist())