import pandas as pd
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

# Download NLTK resources (only needed the first time)
nltk.download('punkt')
nltk.download('stopwords')

# Load cleaned dataset
df = pd.read_csv("data/processed/processed_customer_support_tickets.csv")

# Initialize
stemmer = PorterStemmer()
stop_words = set(stopwords.words("english"))

# NLP Function
def preprocess_text(text):
    # Convert to lowercase
    text = str(text).lower()

    # Tokenization
    words = word_tokenize(text)

    # Remove stopwords and non-alphabetic words
    words = [word for word in words if word.isalpha() and word not in stop_words]

    # Stemming
    words = [stemmer.stem(word) for word in words]

    return " ".join(words)

# Apply NLP preprocessing
df["Cleaned_Description"] = df["Ticket Description"].apply(preprocess_text)

# Display sample output
print(df[["Ticket Description", "Cleaned_Description"]].head())

# Save processed dataset
df.to_csv("data/processed/nlp_processed_customer_support_tickets.csv", index=False)

print("\nNLP Preprocessing Completed Successfully!")
print("Processed dataset saved in data/processed/")