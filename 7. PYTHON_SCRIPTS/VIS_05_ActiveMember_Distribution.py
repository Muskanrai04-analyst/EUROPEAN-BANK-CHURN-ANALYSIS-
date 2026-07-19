import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("1. DATASET/European_Bank dataset.csv")

# Count Active Members
active_counts = df["IsActiveMember"].value_counts()

# Rename labels
labels = ["Inactive", "Active"]

# Create figure
plt.figure(figsize=(7,5))

# Create chart
bars = plt.bar(labels, active_counts.values, color=["tomato", "mediumseagreen"])

# Add values
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height + 50,
        f"{int(height)}",
        ha="center",
        fontsize=11,
        fontweight="bold"
    )

plt.title("Customer Activity Status", fontsize=15, fontweight="bold")
plt.xlabel("Member Status")
plt.ylabel("Number of Customers")

plt.grid(axis="y", linestyle="--", alpha=0.4)

plt.tight_layout()

plt.show()