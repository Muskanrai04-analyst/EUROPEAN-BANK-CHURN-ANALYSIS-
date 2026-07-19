import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("1. DATASET/European_Bank dataset.csv")

# Count customers by gender
gender_counts = df["Gender"].value_counts()

# Create figure
plt.figure(figsize=(7, 5))

# Colors
colors = ["mediumpurple", "steelblue"]

# Create bar chart
bars = plt.bar(gender_counts.index, gender_counts.values, color=colors)

# Add values on top of bars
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

# Title and labels
plt.title("Customer Distribution by Gender", fontsize=15, fontweight="bold")
plt.xlabel("Gender")
plt.ylabel("Number of Customers")

plt.grid(axis="y", linestyle="--", alpha=0.4)

plt.tight_layout()

plt.show()