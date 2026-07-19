import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("1. DATASET/European_Bank dataset.csv")

# Count number of products
product_counts = df["NumOfProducts"].value_counts().sort_index()

# Create figure
plt.figure(figsize=(8,5))

# Create bar chart
bars = plt.bar(
    product_counts.index.astype(str),
    product_counts.values,
    color=["steelblue", "mediumseagreen", "orange", "crimson"]
)

# Add values on bars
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

plt.title("Distribution of Number of Products", fontsize=15, fontweight="bold")
plt.xlabel("Number of Products")
plt.ylabel("Number of Customers")

plt.grid(axis="y", linestyle="--", alpha=0.4)

plt.tight_layout()

plt.show()