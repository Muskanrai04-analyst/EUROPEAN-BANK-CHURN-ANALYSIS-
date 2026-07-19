import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("1. DATASET/European_Bank dataset.csv")

# Create Balance Segments
bins = [-1, 0, 100000, float('inf')]
labels = ["Zero Balance", "Low Balance", "High Balance"]

df["BalanceSegment"] = pd.cut(df["Balance"], bins=bins, labels=labels)

# Calculate churn rate
balance_churn = df.groupby("BalanceSegment")["Exited"].mean() * 100

# Plot
plt.figure(figsize=(8,5))

bars = plt.bar(
    balance_churn.index.astype(str),
    balance_churn.values,
    color=["royalblue", "orange", "crimson"]
)

for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height() + 0.5,
        f"{bar.get_height():.1f}%",
        ha="center",
        fontweight="bold"
    )

plt.title("Customer Churn Rate by Balance Segment", fontsize=14, fontweight="bold")
plt.xlabel("Balance Segment")
plt.ylabel("Churn Rate (%)")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()

plt.show()