from bs4 import BeautifulSoup
import requests

HEADERS = {'User-Agent': 'CCBot/2.0',
           'Accept-Language': 'en-US,en;q=0.5',
}

def get_prices():
    product_urls = ["https://appbrewery.github.io/instant_pot/"]
    preferred_prices = [100]

    prices = []

    for i in range(len(product_urls)):
        try:
            response = requests.get(product_urls[i], headers=HEADERS)
            response.raise_for_status()
        except requests.RequestException as e:
            print(f"Failed to get price data: {e}")
            continue

        soup = BeautifulSoup(response.text, "html.parser")

        # price_whole = soup.select_one("span.a-price-whole")
        # price_fraction = soup.select_one("span.a-price-fraction")
        # price = float(price_whole.text.strip() + price_fraction.text.strip())

        price = soup.find(class_="a-offscreen").get_text()
        price = float(price.split("$")[1])

        product_title = soup.find(id="productTitle").get_text(strip=True)
        product_title = ' '.join(product_title.split())

        prices.append({
            "product_title": product_title,
            "price": price,
            "url": product_urls[i],
            "preferred_price": preferred_prices[i],
        })

    return prices


# print(get_prices()[0])