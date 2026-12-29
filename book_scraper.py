
import requests
from bs4 import BeautifulSoup
import csv

url = "https://books.toscrape.com/"

print("Starting Web Scraper...")

response = requests.get(url, timeout=15)

if response.status_code == 200:

    print("Website connected successfully!")

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    with open("books.csv", "w", newline="", encoding="utf-8-sig") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Book Name",
            "Price (GBP)",
            "Availability",
            "Rating"
        ])

        for book in books:

            name = book.h3.a["title"]

            price = book.find(
                "p", class_="price_color"
            ).text.strip().replace("Â£", "£")

            availability = book.find(
                "p", class_="in stock availability"
            ).text.strip()

            rating = book.p["class"][1]

            writer.writerow([
                name,
                price,
                availability,
                rating
            ])

            print("Collected:", name, "|", price)

    print("\nScraping Completed Successfully!")
    print("Total books collected:", len(books))
    print("Data saved in books.csv")

else:
    print("Website request failed:", response.status_code)
