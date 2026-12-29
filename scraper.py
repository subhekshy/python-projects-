import requests
from bs4 import BeautifulSoup
import csv
from urllib.parse import urljoin

# Starting website
url = "https://books.toscrape.com/"

# Store collected books
all_books = []

print("Starting Automated Web Scraper...")

while url:

    print("\nScraping:", url)

    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        books = soup.find_all("article", class_="product_pod")

        for book in books:

            name = book.h3.a["title"]

            price = book.find(
                "p", class_="price_color"
            ).get_text(strip=True).replace("Â£", "£")

            availability = book.find(
                "p", class_="instock availability"
            ).get_text(strip=True)

            rating = book.p["class"][1]

            book_url = urljoin(
                url, book.h3.a["href"]
            )

            book_data = {
                "Book Name": name,
                "Price": price,
                "Availability": availability,
                "Rating": rating,
                "Product URL": book_url
            }

            all_books.append(book_data)

            print("Collected:", name)

        # Find next page
        next_button = soup.find("li", class_="next")

        if next_button:
            next_page = next_button.a["href"]
            url = urljoin(url, next_page)
        else:
            url = None

    except requests.RequestException as error:
        print("Website error:", error)
        break

# Save collected data
if all_books:

    with open(
        "books.csv",
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=all_books[0].keys()
        )

        writer.writeheader()
        writer.writerows(all_books)

    print("\nScraping Completed!")
    print("Total books collected:", len(all_books))
    print("Data saved in books.csv")

else:
    print("No books collected.")
