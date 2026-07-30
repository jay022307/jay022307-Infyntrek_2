import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report
import joblib

# Load TF-IDF features
X = pd.read_csv("data/processed/tfidf_features.csv")

# Load original dataset to get labels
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

# Train model
model = MultinomialNB()
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)

print("Naive Bayes Accuracy:", accuracy)

print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))

# Save model
joblib.dump(model, "models/naive_bayes_model.pkl")

print("\nModel saved successfully in models/")