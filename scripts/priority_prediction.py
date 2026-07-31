import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

# ==========================================
# Load Dataset
# ==========================================
df = pd.read_csv("data/processed/nlp_processed_customer_support_tickets.csv")

print("Dataset Loaded Successfully!\n")

# ==========================================
# Features and Target
# ==========================================

# Use the cleaned text generated during NLP preprocessing
X = df["Cleaned_Description"].fillna("").astype(str)

# Predict Ticket Priority
y = df["Ticket Priority"]

# ==========================================
# TF-IDF Feature Extraction
# ==========================================
vectorizer = TfidfVectorizer(max_features=5000)

X = vectorizer.fit_transform(X)

# ==========================================
# Train-Test Split
# ==========================================
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# ==========================================
# Random Forest Model
# ==========================================
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# ==========================================
# Prediction
# ==========================================
y_pred = model.predict(X_test)

# ==========================================
# Evaluation
# ==========================================

accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, average="weighted")
recall = recall_score(y_test, y_pred, average="weighted")
f1 = f1_score(y_test, y_pred, average="weighted")

print("=" * 50)
print("Priority Prediction Results")
print("=" * 50)

print(f"Accuracy : {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall   : {recall:.4f}")
print(f"F1 Score : {f1:.4f}")

print("\nClassification Report\n")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix\n")
print(confusion_matrix(y_test, y_pred))

# ==========================================
# Save Model
# ==========================================

os.makedirs("models", exist_ok=True)

joblib.dump(model, "models/priority_model.pkl")
joblib.dump(vectorizer, "models/priority_vectorizer.pkl")

print("\nPriority Model Saved Successfully!")
print("Location : models/priority_model.pkl")

print("\nVectorizer Saved Successfully!")
print("Location : models/priority_vectorizer.pkl")