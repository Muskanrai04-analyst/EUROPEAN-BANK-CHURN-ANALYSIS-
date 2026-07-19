import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("1. DATASET/European_Bank dataset.csv")

# Create Tenure Groups
bins = [-1, 2, 6, 10]
labels = ["New (0-2)", "Mid-term (3-6)", "Long-term (7-10)"]

df["TenureGroup"] = pd.cut(df["Tenure"], bins=bins, labels=labels)

# Calculate churn rate
tenure_churn = df.groupby("TenureGroup")["Exited"].mean() * 100

# Plot
plt.figure(figsize=(8,5))

bars = plt.bar(
    tenure_churn.index.astype(str),
    tenure_churn.values,
    color=["tomato", "gold", "seagreen"]
)

for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height() + 0.5,
        f"{bar.get_height():.1f}%",
        ha="center",
        fontweight="bold"
    )

plt.title("Customer Churn Rate by Tenure Group", fontsize=14, fontweight="bold")
plt.xlabel("Tenure Group")
plt.ylabel("Churn Rate (%)")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()

plt.show()