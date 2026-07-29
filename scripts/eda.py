import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv("data/raw/customer_support_tickets.csv")

# Display first 5 rows
print("\nFirst 5 Rows:")
print(df.head())

# Display shape of dataset
print("\nShape of Dataset:")
print(df.shape)

# Display column names
print("\nColumn Names:")
print(df.columns)

# Display dataset information
print("\nDataset Information:")
df.info()

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Display summary statistics
print("\nSummary Statistics:")
print(df.describe(include='all'))

# -----------------------------
# Visualizations
# -----------------------------

# Ticket Type Distribution
plt.figure(figsize=(8,5))
sns.countplot(data=df, x="Ticket Type")
plt.title("Ticket Type Distribution")
plt.xticks(rotation=45)
plt.show()

# Ticket Priority Distribution
plt.figure(figsize=(6,4))
sns.countplot(data=df, x="Ticket Priority")
plt.title("Ticket Priority Distribution")
plt.show()

# Ticket Status Distribution
plt.figure(figsize=(6,4))
sns.countplot(data=df, x="Ticket Status")
plt.title("Ticket Status Distribution")
plt.show()

print("\nEDA Completed Successfully!")