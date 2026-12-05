import json
import os
import sys

baseline = json.load(open("perf/baseline.json"))
current = json.load(open("perf/current.json"))
limits = {"p95_ms": float(os.getenv("P95_LIMIT_PERCENT", "10")),
          "p99_ms": float(os.getenv("P99_LIMIT_PERCENT", "20")),
          "peak_memory_bytes": float(os.getenv("MEMORY_LIMIT_PERCENT", "15"))}
failures = []
for metric, limit in limits.items():
    old, new = baseline[metric], current[metric]
    if old > 0 and new > old * (1 + limit / 100):
        failures.append(
            f"{metric}: baseline={old}, current={new}, limit=+{limit}%")
if failures:
    print("Performance gate FAILED\n" + "\n".join(failures))
    sys.exit(1)
print("Performance OK")
