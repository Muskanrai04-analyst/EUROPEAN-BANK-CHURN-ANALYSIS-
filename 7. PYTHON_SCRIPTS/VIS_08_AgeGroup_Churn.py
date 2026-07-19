import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("1. DATASET/European_Bank dataset.csv")

# Create Age Groups
bins = [0, 30, 45, 60, 100]
labels = ["<30", "30-45", "46-60", "60+"]

df["AgeGroup"] = pd.cut(
    df["Age"],
    bins=bins,
    labels=labels,
    right=False
)

# Calculate churn rate
age_churn = (
    df.groupby("AgeGroup")["Exited"]
      .mean() * 100
)

# Create figure
plt.figure(figsize=(8,5))

bars = plt.bar(
    age_churn.index.astype(str),
    age_churn.values,
    color=["royalblue", "gold", "darkorange", "crimson"]
)

# Percentage labels
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height + 0.5,
        f"{height:.1f}%",
        ha="center",
        fontsize=11,
        fontweight="bold"
    )

plt.title("Customer Churn Rate by Age Group",
          fontsize=15,
          fontweight="bold")

plt.xlabel("Age Group")
plt.ylabel("Churn Rate (%)")

plt.ylim(0, max(age_churn.values)+8)

plt.grid(axis="y", linestyle="--", alpha=0.4)

plt.tight_layout()

plt.show()