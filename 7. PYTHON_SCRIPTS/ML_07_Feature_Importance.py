import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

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

# Feature Scaling
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Train Model
model = LogisticRegression(random_state=42)
model.fit(X_train, y_train)

# Feature Importance
importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": abs(model.coef_[0])
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print(importance)

# Plot
plt.figure(figsize=(10,6))

plt.barh(
    importance["Feature"],
    importance["Importance"]
)

plt.title("Feature Importance - Logistic Regression")
plt.xlabel("Importance")

plt.gca().invert_yaxis()

plt.tight_layout()
plt.show()