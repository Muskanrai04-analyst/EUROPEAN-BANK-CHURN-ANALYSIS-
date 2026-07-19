import pandas as pd

df = pd.read_csv("1. DATASET/European_Bank dataset.csv")

print("Dataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)