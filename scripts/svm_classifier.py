import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, classification_report

# Load TF-IDF features
X = pd.read_csv("data/processed/tfidf_features.csv")

# Load original dataset
df = pd.read_csv("data/processed/nlp_processed_customer_support_tickets.csv")

# Target column
y = df["Ticket Type"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train SVM model
model = LinearSVC(random_state=42)
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)

print("SVM Accuracy:", accuracy)

print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))

# Create models folder if needed
os.makedirs("models", exist_ok=True)

# Save model
joblib.dump(model, "models/svm_model.pkl")

print("\nSVM model saved successfully in models/")