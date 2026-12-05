import json
import statistics
import sys
import time
import tracemalloc
from app.orders import parse_orders

sample = [f"{i},item{i},{i % 5 + 1},{i * 0.5 + 1}" for i in range(5000)]
times = []
tracemalloc.start()
for _ in range(200):
    start = time.perf_counter()
    parse_orders(sample)
    times.append((time.perf_counter() - start) * 1000)
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
ordered = sorted(times)
result = {"mean_ms": round(statistics.mean(times), 4),
          "p95_ms": round(ordered[int(.95 * len(ordered)) - 1], 4),
          "p99_ms": round(ordered[int(.99 * len(ordered)) - 1], 4),
          "peak_memory_bytes": int(peak)}
with open(sys.argv[1], "w") as f:
    json.dump(result, f, indent=2)
print(json.dumps(result, indent=2))
