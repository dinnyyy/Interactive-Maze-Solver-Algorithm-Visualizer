import matplotlib.pyplot as plt

def plot_results(df):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    for name in df["Name"].unique():
        subset = df[df["Name"] == name]
        ax1.plot(subset["Maze_size"], subset["Speed"], 
                label=name, marker=None, linewidth=2, markersize=6)
    
    ax1.set_xlabel("Maze Size")
    ax1.set_ylabel("Time (ms)")
    ax1.set_title("Algorithm Speed Comparison")
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    for name in df["Name"].unique():
        subset = df[df["Name"] == name]
        ax2.plot(subset["Maze_size"], subset["Memory"], 
                label=name, marker=None, linewidth=2, markersize=6)
    
    ax2.set_xlabel("Maze Size")
    ax2.set_ylabel("Memory (KB)")
    ax2.set_title("Algorithm Memory Usage Comparison")
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()