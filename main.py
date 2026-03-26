import time
import csv
import sys
import os
import json

from algorithms import ALGORITHMS, SKIP

sys.setrecursionlimit(5000000)

DATA_TYPES = ["random", "sorted", "reverse_sorted", "nearly_sorted", "flat"]
DATA_DIR = "test_data"

sizes = []
for filename in sorted(os.listdir(DATA_DIR)):
    if filename.endswith(".json"):
        n = int(filename.split("_n")[1].replace(".json", ""))
        if n not in sizes:
            sizes.append(n)
sizes.sort()

os.makedirs("results", exist_ok=True)
path = os.path.join("results", "results.csv")

with open(path, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["algorithm", "data_type", "n", "time_s"])

    total = len(sizes) * len(DATA_TYPES) * len(ALGORITHMS)
    done = 0

    for n in sizes:
        for data_type in DATA_TYPES:
            filename = os.path.join(DATA_DIR, f"{data_type}_n{n}.json")
            with open(filename, "r") as jf:
                lists = json.load(jf)

            for algo_name, sort_fn in ALGORITHMS.items():
                done += 1

                if algo_name in SKIP and n > 10000:
                    print(f"[{done}/{total}] {algo_name:16s} | n={n:>10,} | {data_type:15s} | skip")
                    continue

                times = []
                for arr in lists:
                    t0 = time.perf_counter()
                    sort_fn(arr)
                    t1 = time.perf_counter()
                    times.append(t1 - t0)

                median_time = sorted(times)[len(times) // 2]
                writer.writerow([algo_name, data_type, n, format(median_time, '.10f')])
                print(f"[{done}/{total}] {algo_name:16s} | n={n:>10,} | {data_type:15s} | {median_time:.8f} s")

print(f"\nRezultate salvate in: {path}")