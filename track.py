from bs4 import BeautifulSoup
import requests

HEADERS = {'User-Agent': 'CCBot/2.0',
           'Accept-Language': 'en-US,en;q=0.5',
}

def get_exchange_rate():
    try:
        response = requests.get("https://api.exchangerate-api.com/v4/latest/USD")
        response.raise_for_status()
        return response.json()["rates"]["ZAR"]
    except requests.RequestException as e:
        print(f"Failed to get exchange rate: {e}")
        return None

def get_prices():
    product_urls = ["https://www.amazon.com/dp/B075CYMYK6?psc=1&ref_=cm_sw_r_cp_ud_ct_FM9M699VKHTT47YD50Q6"]
    preferred_prices = [1400]

    rate = get_exchange_rate()

    prices = []

    for url, preferred_price in zip(product_urls, preferred_prices):
        try:
            response = requests.get(url, headers=HEADERS)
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
        zar_price = round(price * rate, 2) if rate else price

        product_title = soup.find(id="productTitle").get_text(strip=True)
        product_title = ' '.join(product_title.split())

        prices.append({
            "product_title": product_title,
            "price": zar_price,
            "url": url,
            "preferred_price": preferred_price,
        })

    return prices


# print(get_prices()[0])

