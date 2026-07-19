import pandas as pd

# Load Dataset
df = pd.read_csv("1. DATASET/European_Bank dataset.csv")

# Display first 5 rows
print(df.head())

# Remove unnecessary columns
df = df.drop(["CustomerId", "Surname"], axis=1)

# Convert categorical variables into numbers
df = pd.get_dummies(df, columns=["Geography", "Gender"], drop_first=True)

print("\nColumns after encoding:\n")
print(df.columns)

print("\nDataset Shape:")
print(df.shape)