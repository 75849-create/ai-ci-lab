import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split

FEATURES = [
    "files_changed", "lines_changed", "deps_updated",
    "test_duration_trend", "author_recent_commits",
    "critical_files_changed"
]

df = pd.read_csv("ml/build_history.csv")

X_train, X_test, y_train, y_test = train_test_split(
    df[FEATURES], df.failed, test_size=0.25,
    stratify=df.failed, random_state=42
)

models = {
    "logreg": LogisticRegression(max_iter=5000),
    "forest": RandomForestClassifier(random_state=42, n_estimators=150)
}

metrics = []

for name, model in models.items():
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    tn, fp, fn, tp = confusion_matrix(
        y_test, pred, labels=[0, 1]
    ).ravel()

    precision = precision_score(y_test, pred, zero_division=0)
    recall = recall_score(y_test, pred, zero_division=0)
    far = fp / (fp + tn) if fp + tn else 0
    auc = roc_auc_score(y_test, model.predict_proba(X_test)[:, 1])

    print(
        f"{name}: precision={precision:.3f}, "
        f"recall={recall:.3f}, false_alarm_rate={far:.3f}, "
        f"ROC-AUC={auc:.3f}"
    )

    metrics.append((name, precision, recall, far))

    if name == "forest":
        print("Top forest features:", sorted(
            zip(FEATURES, model.feature_importances_),
            key=lambda x: x[1], reverse=True
        )[:3])

best = max(metrics, key=lambda x: x[1] + x[2] - x[3])[0]
joblib.dump(models[best], "ml/model.joblib")

with open("ml/metrics.md", "w") as f:
    f.write("| Model | Precision | Recall | False alarm rate |\n")
    f.write("|---|---:|---:|---:|\n")
    for row in metrics:
        f.write(
            f"| {row[0]} | {row[1]:.3f} | "
            f"{row[2]:.3f} | {row[3]:.3f} |\n"
        )
    f.write(f"\nSelected **{best}** using precision + recall - false alarm rate.\n")

print("Saved model:", best)