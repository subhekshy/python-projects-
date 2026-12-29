
import requests
from bs4 import BeautifulSoup
import csv

# Website URL
url = "https://books.toscrape.com/"

print("Starting Web Scraper...")

# Send request to website
response = requests.get(url, timeout=15)

if response.status_code == 200:

    print("Website connected successfully!")

    # Read HTML content
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all books
    books = soup.find_all("article", class_="product_pod")

    # Create CSV file
    with open("books.csv", "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        # CSV headings
        writer.writerow([
            "Book Name",
            "Price",
            "Availability",
            "Rating"
        ])

        # Extract information from each book
        for book in books:

            name = book.h3.a["title"]

            price = book.find(
                "p", class_="price_color"
            ).text.strip()

            availability = book.find(
                "p", class_="instock availability"
            ).text.strip()

            rating = book.p["class"][1]

            # Save information
            writer.writerow([
                name,
                price,
                availability,
                rating
            ])

            print("Collected:", name)

    print("\nScraping Completed Successfully!")
    print("Total books collected:", len(books))
    print("Data saved in books.csv")

else:
    print("Website request failed:", response.status_code)
