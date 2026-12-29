
import pandas as pd

print("Starting Data Analysis...")

# Read cleaned CSV file
df = pd.read_csv("cleaned_books.csv")

# Calculate average price
average_price = df["Price"].mean()

# Find most expensive book
expensive_book = df.loc[df["Price"].idxmax()]

# Find cheapest book
cheapest_book = df.loc[df["Price"].idxmin()]

# Count books by rating
rating_count = df["Rating"].value_counts()

# Count available books
available_books = df[
    df["Availability"].str.contains("In stock", case=False)
]

print("\n========== BOOK DATA ANALYSIS ==========")

print("\nTotal Books:", len(df))

print("\nAverage Book Price: £", round(average_price, 2))

print("\nMost Expensive Book:")
print("Name:", expensive_book["Book Name"])
print("Price: £", expensive_book["Price"])

print("\nCheapest Book:")
print("Name:", cheapest_book["Book Name"])
print("Price: £", cheapest_book["Price"])

print("\nBooks by Rating:")
print(rating_count)

print("\nAvailable Books:", len(available_books))

# Save rating analysis
rating_count.to_csv("rating_analysis.csv", header=["Number of Books"])

print("\nAnalysis Completed Successfully!")
print("Rating analysis saved in rating_analysis.csv")
