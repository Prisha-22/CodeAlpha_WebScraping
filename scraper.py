import requests
from bs4 import BeautifulSoup
import pandas as pd


URL = "https://books.toscrape.com/"


def fetch_webpage(url):

    response = requests.get(url)

    if response.status_code == 200:
        return response.text

    else:
        print("Failed to retrieve webpage")
        return None


def scrape_books(html_content):

    soup = BeautifulSoup(html_content, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    book_data = []

    for book in books:

        title = book.h3.a["title"]

        price = book.find(
            "p",
            class_="price_color"
        ).text

        availability = book.find(
            "p",
            class_="instock availability"
        ).text.strip()

        rating = book.p["class"][1]

        book_data.append({
            "Title": title,
            "Price": price,
            "Availability": availability,
            "Rating": rating
        })

    return pd.DataFrame(book_data)


def save_dataset(dataframe):

    dataframe.to_csv("data/books.csv", index=False)

    print("Dataset saved successfully!")


def main():

    html_content = fetch_webpage(URL)

    if html_content:

        dataframe = scrape_books(html_content)

        save_dataset(dataframe)

        print(dataframe.head())


if __name__ == "__main__":
    main()