import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("1. DATASET/European_Bank dataset.csv")

# Create Salary Groups using median salary
median_salary = df["EstimatedSalary"].median()

df["SalaryGroup"] = df["EstimatedSalary"].apply(
    lambda x: "High Salary" if x >= median_salary else "Low Salary"
)

# Create Balance Groups
df["BalanceGroup"] = df["Balance"].apply(
    lambda x: "High Balance" if x >= 100000 else "Low Balance"
)

# Calculate churn rates
salary_churn = df.groupby("SalaryGroup")["Exited"].mean() * 100
balance_churn = df.groupby("BalanceGroup")["Exited"].mean() * 100

# Plot
fig, axes = plt.subplots(1, 2, figsize=(12,5))

# Salary Chart
bars1 = axes[0].bar(
    salary_churn.index,
    salary_churn.values,
    color=["royalblue", "orange"]
)

axes[0].set_title("Churn by Salary Group")
axes[0].set_ylabel("Churn Rate (%)")
axes[0].grid(axis="y", linestyle="--", alpha=0.4)

for bar in bars1:
    axes[0].text(
        bar.get_x()+bar.get_width()/2,
        bar.get_height()+0.5,
        f"{bar.get_height():.1f}%",
        ha="center",
        fontweight="bold"
    )

# Balance Chart
bars2 = axes[1].bar(
    balance_churn.index,
    balance_churn.values,
    color=["green", "crimson"]
)

axes[1].set_title("Churn by Balance Group")
axes[1].set_ylabel("Churn Rate (%)")
axes[1].grid(axis="y", linestyle="--", alpha=0.4)

for bar in bars2:
    axes[1].text(
        bar.get_x()+bar.get_width()/2,
        bar.get_height()+0.5,
        f"{bar.get_height():.1f}%",
        ha="center",
        fontweight="bold"
    )

plt.suptitle(
    "Salary vs Balance Churn Comparison",
    fontsize=15,
    fontweight="bold"
)

plt.tight_layout()

plt.show()