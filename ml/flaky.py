import pandas as pd

df = pd.read_csv("ml/test_runs.csv").sort_values(["test", "run"])
df["failed"] = (df.result == "fail").astype(int)


def flips(series):
    return int(series.diff().fillna(0).ne(0).sum())


counts = df.groupby("test").size()
rates = (df.groupby("test").failed.apply(flips) /
         (counts - 1)).sort_values(ascending=False)
print(rates.to_string())
with open("quarantine.txt", "w") as f:
    for test, rate in rates.items():
        if rate >= .20:
            f.write(test + "\n")
