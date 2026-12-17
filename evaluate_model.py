
import pandas as pd
import joblib
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    ConfusionMatrixDisplay
)

# Load dataset
df = pd.read_csv("dataset/cleaned_phishing.csv")

# Feature extraction
def extract_features(url):
    url = str(url)

    return [
        len(url),
        url.count("."),
        url.count("-"),
        url.count("/"),
        url.count("@"),
        url.count("?"),
        url.count("="),
        sum(char.isdigit() for char in url)
    ]

# Prepare data
X = df["domain"].apply(extract_features).tolist()
y = df["label"].astype(int)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Load trained model
model = joblib.load("models/phishing_model.pkl")

# Predict results
predictions = model.predict(X_test)

# Evaluation report
print("\nPHISHGUARD AI - EVALUATION REPORT")
print("----------------------------------")

print("Accuracy:", round(accuracy_score(y_test, predictions) * 100, 2), "%")
print("Precision:", round(precision_score(y_test, predictions) * 100, 2), "%")
print("Recall:", round(recall_score(y_test, predictions) * 100, 2), "%")
print("F1 Score:", round(f1_score(y_test, predictions) * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, predictions))

# Generate confusion matrix
ConfusionMatrixDisplay.from_predictions(
    y_test,
    predictions,
    display_labels=["Legitimate", "Phishing"],
    cmap="Blues"
)

plt.title("PhishGuard AI - Confusion Matrix")
plt.tight_layout()

# Save confusion matrix
plt.savefig("confusion_matrix.png")

print("\nConfusion matrix saved successfully!")

plt.show()
