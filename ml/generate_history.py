import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 600

critical_files_changed = rng.binomial(1, 0.25, n)

df = pd.DataFrame({
    "files_changed": rng.integers(1, 40, n),
    "lines_changed": rng.integers(5, 1500, n),
    "deps_updated": rng.integers(0, 8, n),
    "test_duration_trend": rng.normal(0.08, 0.12, n).clip(-0.2, 0.6),
    "author_recent_commits": rng.integers(0, 15, n),
    "critical_files_changed": critical_files_changed,
})

score = (
    0.04 * df.files_changed
    + 0.0015 * df.lines_changed
    + 0.25 * df.deps_updated
    + 1.2 * df.test_duration_trend
    - 0.035 * df.author_recent_commits
    + 1.2 * df.critical_files_changed
    - 3.2
    + rng.normal(0, 0.35, n)
)

df["failed"] = (
    rng.random(n) < 1 / (1 + np.exp(-score))
).astype(int)

df.to_csv("ml/build_history.csv", index=False)

rows = []
for number in range(1, 6):
    chance = 0.0 if number <= 2 else (0.35 if number <= 4 else 0.42)
    for run in range(1, 21):
        rows.append({
            "test": f"test_{number}",
            "run": run,
            "result": "fail" if rng.random() < chance else "pass"
        })

pd.DataFrame(rows).to_csv("ml/test_runs.csv", index=False)

print("Synthetic build history and test runs generated.")