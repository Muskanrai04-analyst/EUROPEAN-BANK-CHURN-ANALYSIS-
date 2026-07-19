import matplotlib.pyplot as plt
import numpy as np

# Metrics
metrics = ["Precision", "Recall", "F1-Score"]

# Logistic Regression
logistic = [0.55, 0.20, 0.29]

# Random Forest
random_forest = [0.76, 0.47, 0.58]

x = np.arange(len(metrics))
width = 0.35

plt.figure(figsize=(8,5))

bars1 = plt.bar(x - width/2, logistic, width, label="Logistic Regression")
bars2 = plt.bar(x + width/2, random_forest, width, label="Random Forest")

plt.title("Precision, Recall & F1-Score Comparison")
plt.ylabel("Score")
plt.xticks(x, metrics)
plt.ylim(0, 1)
plt.legend()

# Value Labels
for bar in bars1:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height + 0.02,
        f"{height:.2f}",
        ha="center",
        fontsize=9
    )

for bar in bars2:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height + 0.02,
        f"{height:.2f}",
        ha="center",
        fontsize=9
    )

plt.tight_layout()
plt.show()