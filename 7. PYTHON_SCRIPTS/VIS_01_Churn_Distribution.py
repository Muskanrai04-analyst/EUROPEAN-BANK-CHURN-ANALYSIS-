import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv("1. DATASET/European_Bank dataset.csv")

# Count customers by churn status
churn_counts = df["Exited"].value_counts()

# Create the figure
plt.figure(figsize=(6,4))

# Create the bar chart
plt.bar(["Stayed", "Exited"], churn_counts)

# Add title and labels
plt.title("Customer Churn Distribution")
plt.xlabel("Customer Status")
plt.ylabel("Number of Customers")

# Show the chart
plt.show()