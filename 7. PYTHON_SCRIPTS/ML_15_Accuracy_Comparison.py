import matplotlib.pyplot as plt

models = ["Logistic Regression", "Random Forest"]
accuracy = [81.10, 86.60]

plt.figure(figsize=(6,5))

bars = plt.bar(models, accuracy)

plt.title("Accuracy Comparison")
plt.ylabel("Accuracy (%)")
plt.ylim(75,90)

for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x()+bar.get_width()/2,
             height+0.3,
             f"{height:.2f}%",
             ha='center')

plt.tight_layout()
plt.show()