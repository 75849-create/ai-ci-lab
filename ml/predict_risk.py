import os
import subprocess
import sys
import joblib
import pandas as pd

FEATURES = ["files_changed", "lines_changed", "deps_updated",
            "test_duration_trend", "author_recent_commits"]
base_ref = sys.argv[1] if len(sys.argv) > 1 else "origin/main"
diff = subprocess.run(["git", "diff", "--numstat", f"{base_ref}...HEAD"],
                      capture_output=True, text=True, check=True).stdout
files_changed = lines_changed = deps_updated = 0
for line in diff.splitlines():
    parts = line.split("\t")
    if len(parts) != 3:
        continue
    added, deleted, path = parts
    files_changed += 1
    if added.isdigit():
        lines_changed += int(added)
    if deleted.isdigit():
        lines_changed += int(deleted)
    if path.endswith("requirements.txt") and added.isdigit():
        deps_updated += int(added)
commits = subprocess.run(["git", "rev-list", "--count", f"{base_ref}..HEAD"],
                         capture_output=True, text=True).stdout.strip()
values = {
    "files_changed": files_changed,
    "lines_changed": lines_changed,
    "deps_updated": deps_updated,
    "test_duration_trend": min(
        lines_changed / 10000,
        0.6),
    "author_recent_commits": int(
        commits or 0)}
model = joblib.load("ml/model.joblib")
prob = float(model.predict_proba(
    pd.DataFrame([values], columns=FEATURES))[0][1])
level = "LOW" if prob < .30 else ("MEDIUM" if prob < .60 else "HIGH")
reasons = sorted(values.items(), key=lambda item: abs(
    item[1]), reverse=True)[:2]
body = f"## Build risk: {level} ({prob:.3f})\n\n" + "\n".join(
    f"- {key}: {value}" for key, value in reasons) + "\n"
print(body)
open("risk_comment.md", "w").write(body)
open("risk_level.txt", "w").write(level + "\n")
if os.getenv("GITHUB_OUTPUT"):
    with open(os.environ["GITHUB_OUTPUT"], "a") as output:
        output.write(f"level={level}\n")
