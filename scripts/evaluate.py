import os
import joblib
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    ConfusionMatrixDisplay
)

# Load data
X = pd.read_csv("data/processed/tfidf_features.csv")
df = pd.read_csv("data/processed/nlp_processed_customer_support_tickets.csv")
y = df["Ticket Type"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Load saved models
nb_model = joblib.load("models/naive_bayes_model.pkl")
svm_model = joblib.load("models/svm_model.pkl")

# Predictions
nb_pred = nb_model.predict(X_test)
svm_pred = svm_model.predict(X_test)

# Function to print metrics
def evaluate_model(name, y_true, y_pred):
    print(f"\n{name}")
    print("-" * 40)
    print("Accuracy :", accuracy_score(y_true, y_pred))
    print("Precision:", precision_score(y_true, y_pred, average="weighted"))
    print("Recall   :", recall_score(y_true, y_pred, average="weighted"))
    print("F1 Score :", f1_score(y_true, y_pred, average="weighted"))

# Print metrics
evaluate_model("Naive Bayes", y_test, nb_pred)
evaluate_model("SVM", y_test, svm_pred)

# Create outputs folder
os.makedirs("outputs", exist_ok=True)

# Confusion Matrix - Naive Bayes
disp = ConfusionMatrixDisplay(
    confusion_matrix=confusion_matrix(y_test, nb_pred),
    display_labels=nb_model.classes_
)
disp.plot(xticks_rotation=45)
plt.title("Naive Bayes Confusion Matrix")
plt.tight_layout()
plt.savefig("outputs/naive_bayes_confusion_matrix.png")
plt.close()

# Confusion Matrix - SVM
disp = ConfusionMatrixDisplay(
    confusion_matrix=confusion_matrix(y_test, svm_pred),
    display_labels=svm_model.classes_
)
disp.plot(xticks_rotation=45)
plt.title("SVM Confusion Matrix")
plt.tight_layout()
plt.savefig("outputs/svm_confusion_matrix.png")
plt.close()

print("\nConfusion matrices saved in outputs/")