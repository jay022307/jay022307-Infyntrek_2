import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# ==========================================
# Load Dataset
# ==========================================
df = pd.read_csv("data/processed/nlp_processed_customer_support_tickets.csv")

print("Dataset Loaded Successfully!")

# ==========================================
# Features and Target
# ==========================================

X = df["Cleaned_Description"].fillna("").astype(str)
y = df["Ticket Priority"]

# ==========================================
# TF-IDF
# ==========================================

vectorizer = TfidfVectorizer(max_features=5000)
X = vectorizer.fit_transform(X)

# ==========================================
# Train-Test Split
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# ==========================================
# Random Forest
# ==========================================

rf = RandomForestClassifier(random_state=42)

# ==========================================
# Parameter Grid
# ==========================================

param_grid = {
    "n_estimators": [50, 100],
    "max_depth": [10, 20],
    "min_samples_split": [2, 5]
}

# ==========================================
# GridSearchCV
# ==========================================

grid = GridSearchCV(
    estimator=rf,
    param_grid=param_grid,
    cv=3,
    scoring="accuracy",
    n_jobs=-1,
    verbose=2
)

print("\nRunning GridSearchCV...\n")

grid.fit(X_train, y_train)

# ==========================================
# Best Parameters
# ==========================================

print("\nBest Parameters:")
print(grid.best_params_)

print("\nBest Cross Validation Accuracy:")
print(grid.best_score_)

# ==========================================
# Evaluate Best Model
# ==========================================

best_model = grid.best_estimator_

y_pred = best_model.predict(X_test)

print("\nTest Accuracy:")
print(accuracy_score(y_test, y_pred))

print("\nClassification Report")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix")
print(confusion_matrix(y_test, y_pred))

# ==========================================
# Save Best Model
# ==========================================

os.makedirs("models", exist_ok=True)

joblib.dump(best_model, "models/best_priority_model.pkl")
joblib.dump(vectorizer, "models/best_priority_vectorizer.pkl")

print("\nBest Model Saved Successfully!")