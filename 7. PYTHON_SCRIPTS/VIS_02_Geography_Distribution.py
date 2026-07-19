import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("1. DATASET/European_Bank dataset.csv")

# Count customers by geography
geo_counts = df["Geography"].value_counts()

# Create figure
plt.figure(figsize=(8,5))

# Colors
colors = ["royalblue", "seagreen", "darkorange"]

# Bar chart
bars = plt.bar(geo_counts.index, geo_counts.values, color=colors)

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

# Labels and title
plt.title("Customer Distribution by Geography", fontsize=15, fontweight="bold")
plt.xlabel("Country")
plt.ylabel("Number of Customers")

plt.grid(axis="y", linestyle="--", alpha=0.4)

plt.tight_layout()

plt.show()