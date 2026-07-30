import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

# Load NLP processed dataset
df = pd.read_csv("data/processed/nlp_processed_customer_support_tickets.csv")

# Display column names
print("Columns in dataset:")
print(df.columns)

# Replace 'Ticket Description' with your actual text column name if different
text_column = "Ticket Description"

# Initialize TF-IDF Vectorizer
tfidf = TfidfVectorizer(max_features=1000)

# Convert text into TF-IDF features
X = tfidf.fit_transform(df[text_column].astype(str))

# Convert sparse matrix to DataFrame
tfidf_df = pd.DataFrame(
    X.toarray(),
    columns=tfidf.get_feature_names_out()
)

# Save TF-IDF features
tfidf_df.to_csv("data/processed/tfidf_features.csv", index=False)

print("\nTF-IDF feature extraction completed successfully!")
print("Shape of TF-IDF matrix:", tfidf_df.shape)