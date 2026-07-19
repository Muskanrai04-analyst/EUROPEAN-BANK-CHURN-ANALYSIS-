import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("1. DATASET/European_Bank dataset.csv")

# Create Customer Category
df["CustomerType"] = df["Balance"].apply(
    lambda x: "High Value" if x >= 100000 else "Regular"
)

# Calculate churn rate
customer_churn = df.groupby("CustomerType")["Exited"].mean() * 100

# Plot
plt.figure(figsize=(7,5))

bars = plt.bar(
    customer_churn.index,
    customer_churn.values,
    color=["crimson", "steelblue"]
)

# Add labels
for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height() + 0.5,
        f"{bar.get_height():.1f}%",
        ha="center",
        fontsize=11,
        fontweight="bold"
    )

plt.title("High-Value Customer Churn Rate", fontsize=14, fontweight="bold")
plt.xlabel("Customer Type")
plt.ylabel("Churn Rate (%)")
plt.grid(axis="y", linestyle="--", alpha=0.4)

plt.tight_layout()
plt.show()