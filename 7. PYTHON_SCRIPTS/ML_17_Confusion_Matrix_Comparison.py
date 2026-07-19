import matplotlib.pyplot as plt
import numpy as np

# Confusion Matrix Metrics
metrics = ["True Negative", "False Positive", "False Negative", "True Positive"]

# Logistic Regression
logistic = [1543, 64, 314, 79]

# Random Forest
random_forest = [1549, 58, 210, 183]

x = np.arange(len(metrics))
width = 0.35

plt.figure(figsize=(10,5))

bars1 = plt.bar(x - width/2, logistic, width, label="Logistic Regression")
bars2 = plt.bar(x + width/2, random_forest, width, label="Random Forest")

plt.title("Confusion Matrix Comparison")
plt.xlabel("Confusion Matrix Components")
plt.ylabel("Number of Customers")
plt.xticks(x, metrics)
plt.legend()

# Value Labels
for bar in bars1:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height + 15,
        str(int(height)),
        ha="center",
        fontsize=9
    )

for bar in bars2:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height + 15,
        str(int(height)),
        ha="center",
        fontsize=9
    )

plt.tight_layout()
plt.show()