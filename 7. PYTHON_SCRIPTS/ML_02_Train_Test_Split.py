import pandas as pd
from sklearn.model_selection import train_test_split

# Load Dataset
df = pd.read_csv("1. DATASET/European_Bank dataset.csv")

# Remove unnecessary columns
df = df.drop(["CustomerId", "Surname"], axis=1)

# Encode categorical variables
df = pd.get_dummies(df, columns=["Geography", "Gender"], drop_first=True)

# Features and Target
X = df.drop("Exited", axis=1)
y = df["Exited"]

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training Features :", X_train.shape)
print("Testing Features  :", X_test.shape)
print("Training Target   :", y_train.shape)
print("Testing Target    :", y_test.shape)