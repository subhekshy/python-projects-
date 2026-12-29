
import pandas as pd

print("Starting Data Cleaning...")

# Read original CSV file
df = pd.read_csv("books.csv", encoding="utf-8-sig")

print("\nOriginal Data:")
print(df.head())

# Check total records
print("\nTotal records:", len(df))

# Remove extra spaces from text columns
text_columns = [
    "Book Name",
    "Availability",
    "Rating"
]

for column in text_columns:
    df[column] = df[column].astype("string").str.strip()

# Clean price and convert it into numbers
df["Price"] = (
    df["Price"]
    .astype(str)
    .str.replace(r"[^\d.]", "", regex=True)
)

df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

# Remove duplicate books
df = df.drop_duplicates(subset=["Book Name"])

# Remove rows with missing important information
df = df.dropna(
    subset=["Book Name", "Price", "Rating"]
)

# Save cleaned data
df.to_csv(
    "cleaned_books.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nData Cleaning Completed!")
print("Total cleaned books:", len(df))
print("Cleaned data saved in cleaned_books.csv")

print("\nCleaned Data:")
print(df.head())
