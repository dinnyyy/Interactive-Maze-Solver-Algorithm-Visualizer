import json
import csv

# Paths to your benchmark files
baseline_file = ".benchmarks/Windows-CPython-3.13-64bit/0002_now.json"
now_file = ".benchmarks/Windows-CPython-3.13-64bit/0003_now.json"

# Load JSON data
with open(baseline_file) as f:
    baseline = json.load(f)

with open(now_file) as f:
    now = json.load(f)

rows = []
for b, n in zip(baseline['benchmarks'], now['benchmarks']):
    assert b['name'] == n['name'], f"Mismatch: {b['name']} vs {n['name']}"
    
    row = {
        "Name": b['name'],
        "Baseline_mean_ms": b['stats']['mean'] * 1000,  # convert to ms
        "Now_mean_ms": n['stats']['mean'] * 1000,
        "Change_%": ((n['stats']['mean'] - b['stats']['mean']) / b['stats']['mean']) * 100
    }
    rows.append(row)

with open("benchmark_comparisonnowvsnow2.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print("Saved comparison to benchmark_comparisonnowvsnow2.csv")
