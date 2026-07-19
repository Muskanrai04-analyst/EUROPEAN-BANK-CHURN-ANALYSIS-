import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("1. DATASET/European_Bank dataset.csv")

# Create figure
plt.figure(figsize=(8,5))

# Histogram
plt.hist(df["Age"], bins=20, color="teal", edgecolor="black")

# Title and labels
plt.title("Age Distribution of Customers", fontsize=15, fontweight="bold")
plt.xlabel("Age")
plt.ylabel("Number of Customers")

plt.grid(axis="y", linestyle="--", alpha=0.4)

plt.tight_layout()

plt.show()