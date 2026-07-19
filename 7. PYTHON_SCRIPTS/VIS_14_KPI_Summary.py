import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("1. DATASET/European_Bank dataset.csv")

# -----------------------------
# KPI Calculations
# -----------------------------

overall_churn = df["Exited"].mean() * 100

high_value = df[df["Balance"] >= 100000]
high_value_churn = high_value["Exited"].mean() * 100

inactive = df[df["IsActiveMember"] == 0]
engagement_drop = inactive["Exited"].mean() * 100

geo_risk = (
    df.groupby("Geography")["Exited"]
      .mean()
      .max() * 100
)

# -----------------------------
# Display KPI Cards
# -----------------------------

fig, ax = plt.subplots(figsize=(12,6))

ax.axis("off")

box_style = dict(
    facecolor="#E8F4FF",
    edgecolor="black",
    boxstyle="round,pad=0.8"
)

ax.text(
    0.05,0.75,
    f"Overall Churn Rate\n\n{overall_churn:.1f}%",
    fontsize=14,
    weight="bold",
    bbox=box_style
)

ax.text(
    0.55,0.75,
    f"High Value Churn\n\n{high_value_churn:.1f}%",
    fontsize=14,
    weight="bold",
    bbox=box_style
)

ax.text(
    0.05,0.25,
    f"Inactive Customer Churn\n\n{engagement_drop:.1f}%",
    fontsize=14,
    weight="bold",
    bbox=box_style
)

ax.text(
    0.55,0.25,
    f"Highest Geography Risk\n\n{geo_risk:.1f}%",
    fontsize=14,
    weight="bold",
    bbox=box_style
)

plt.title(
    "European Bank Customer Churn KPIs",
    fontsize=18,
    weight="bold"
)

plt.tight_layout()

plt.show()