import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_csv("tests/test_performance/data/benchmark_comparisonnowvsnow2.csv")
# Display basic statistics
print("=" * 80)
print("BENCHMARK RESULTS SUMMARY")
print("=" * 80)
print(f"\nTotal benchmarks: {len(df)}")
print(f"Average improvement: {df['Change_%'].mean():.2f}%")
print(f"Best improvement: {df['Change_%'].min():.2f}%")
print(f"Worst performance: {df['Change_%'].max():.2f}%")
print("\n" + "=" * 80)

# Display the full table
print("\nDETAILED RESULTS:")
print("=" * 80)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
pd.set_option('display.max_colwidth', None)
print(df.to_string(index=False))
print("\n")

# Extract algorithm and maze size information
df['Algorithm'] = df['Name'].str.extract(r'test_solver_benchmark\[(.*?)-')[0]
df['MazeSize'] = df['Name'].str.extract(r'-(\d+)\]')[0].astype(int)

# Calculate time difference (positive means regression, negative means improvement)
df['Time_Diff'] = df['Now_mean_ms'] - df['Baseline_mean_ms']

# Create a more meaningful visualization
plt.figure(figsize=(14, 8))
sns.set_style("whitegrid")

# Group by algorithm and maze size for better visualization
algorithms = df['Algorithm'].unique()
maze_sizes = sorted(df['MazeSize'].unique())

# Create line plot showing performance change by maze size for each algorithm
for algo in algorithms:
    algo_data = df[df['Algorithm'] == algo].sort_values('MazeSize')
    plt.plot(algo_data['MazeSize'], algo_data['Change_%'], 
             marker='o', linewidth=2.5, markersize=8, label=algo, alpha=0.8)

plt.axhline(y=0, color='black', linestyle='--', alpha=0.7, linewidth=1)
plt.xlabel('Maze Size', fontsize=12, fontweight='bold')
plt.ylabel('Performance Change (%)', fontsize=12, fontweight='bold')
plt.title('Algorithm Performance Change by Maze Size\n(Negative = Improvement, Positive = Degradation)', 
          fontsize=14, fontweight='bold', pad=20)
plt.legend(title='Algorithm', fontsize=11, title_fontsize=12)
plt.grid(True, alpha=0.3)
plt.xticks(maze_sizes)

for _, row in df.iterrows():
    if abs(row['Change_%']) > 50:  
        color = 'green' if row['Change_%'] < 0 else 'red'
        plt.annotate(f"{row['Change_%']:.1f}%", 
                    (row['MazeSize'], row['Change_%']),
                    textcoords="offset points", xytext=(0,10), ha='center',
                    fontsize=9, color=color, fontweight='bold')

plt.tight_layout()
plt.show()

# Print algorithm specific summary
print("=" * 80)
print("PERFORMANCE BY ALGORITHM:")
print("=" * 80)
for algo in df['Algorithm'].unique():
    algo_df = df[df['Algorithm'] == algo]
    print(f"\n{algo}:")
    print(f"  Tests: {len(algo_df)}")
    print(f"  Average change: {algo_df['Change_%'].mean():.2f}%")
    print(f"  Best improvement: {algo_df['Change_%'].min():.2f}%")
    print(f"  Total time saved: {algo_df['Time_Diff'].sum():.2f} ms")
print("\n" + "=" * 80)