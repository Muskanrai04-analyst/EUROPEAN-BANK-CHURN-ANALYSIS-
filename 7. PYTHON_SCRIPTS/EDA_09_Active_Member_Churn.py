import pandas as pd

df = pd.read_csv("1. DATASET/European_Bank dataset.csv")

print(pd.crosstab(df["IsActiveMember"], df["Exited"]))