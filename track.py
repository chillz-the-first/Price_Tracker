from bs4 import BeautifulSoup
import requests

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
    'Accept-Language': 'en-US,en;q=0.9',
}

# Products to track: each is a (url, preferred_price) pair
PRODUCTS = [
    ("https://www.amazon.com/dp/B075CYMYK6?psc=1&ref_=cm_sw_r_cp_ud_ct_FM9M699VKHTT47YD50Q6", 1400),
]


def get_exchange_rate():
    """Fetches the current USD → ZAR exchange rate."""
    try:
        response = requests.get("https://api.exchangerate-api.com/v4/latest/USD", timeout=10)
        response.raise_for_status()
        return response.json()["rates"]["ZAR"]
    except requests.RequestException as e:
        print(f"Failed to get exchange rate: {e}")
        return None

def scrape_product(url):
    """
        Scrapes a single Amazon product page.
        Returns a dict with product_title and usd_price, or None if scraping fails.
    """
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Failed to get price data: {e}")
        return None

    soup = BeautifulSoup(response.text, "html.parser")

    title_tag = soup.find(id="productTitle")
    price_tag = soup.find(class_="a-offscreen")

    if not title_tag or not price_tag:
        print(f"Could not find title or price on page: {url}")
        return None

    product_title = ' '.join(title_tag.get_text(strip=True).split())
    price_text = price_tag.get_text(strip=True)
    price = float((price_text.split("R")[1].replace(",", "")))
    # print(type(price))

    return {
        "product_title": product_title,
        "price": price,
    }
# scrape_product("https://www.amazon.com/dp/B075CYMYK6?psc=1&ref_=cm_sw_r_cp_ud_ct_FM9M699VKHTT47YD50Q6")

def get_prices():
    """
        Scrapes all tracked products and returns a list of dicts with
        title, converted ZAR price, url, and preferred price.
    """
    rate = get_exchange_rate()

    prices = []

    for url, preferred_price in PRODUCTS:
        product = scrape_product(url)
        if product is None:
            continue

        # zar_price = round(product["price"] * rate, 2) if rate else product["price"]

        prices.append({
            "product_title": product["product_title"],
            "price": product["price"],
            "url": url,
            "preferred_price": preferred_price,
        })

    return prices

