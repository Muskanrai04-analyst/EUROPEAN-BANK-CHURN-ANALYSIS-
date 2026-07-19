import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("1. DATASET/European_Bank dataset.csv")

# Create Credit Score Bands
bins = [300, 580, 700, 900]
labels = ["Low", "Medium", "High"]

df["CreditBand"] = pd.cut(df["CreditScore"], bins=bins, labels=labels)

# Calculate churn rate
credit_churn = df.groupby("CreditBand")["Exited"].mean() * 100

# Plot
plt.figure(figsize=(8,5))

bars = plt.bar(
    credit_churn.index.astype(str),
    credit_churn.values,
    color=["red", "orange", "green"]
)

for bar in bars:
    plt.text(
        bar.get_x()+bar.get_width()/2,
        bar.get_height()+0.5,
        f"{bar.get_height():.1f}%",
        ha="center",
        fontweight="bold"
    )

plt.title("Customer Churn Rate by Credit Score Band", fontsize=14, fontweight="bold")
plt.xlabel("Credit Score Band")
plt.ylabel("Churn Rate (%)")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()

plt.show()