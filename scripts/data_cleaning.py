import pandas as pd

# Load the dataset
df = pd.read_csv("data/raw/customer_support_tickets.csv")

# Display missing values before cleaning
print("Missing Values Before Cleaning:")
print(df.isnull().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing values
df["Resolution"] = df["Resolution"].fillna("Not Resolved")
df["First Response Time"] = df["First Response Time"].fillna("Not Available")
df["Time to Resolution"] = df["Time to Resolution"].fillna("Not Available")
df["Customer Satisfaction Rating"] = df["Customer Satisfaction Rating"].fillna(0)

# Remove extra spaces from text columns
text_columns = df.select_dtypes(include="object").columns

for column in text_columns:
    df[column] = df[column].str.strip()

# Display missing values after cleaning
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# Save cleaned dataset
df.to_csv("data/processed/processed_customer_support_tickets.csv", index=False)

print("\nData Cleaning Completed Successfully!")
print("Cleaned dataset saved in data/processed/")