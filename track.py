import sys

from bs4 import BeautifulSoup
import requests

try:
    response = requests.get("https://appbrewery.github.io/instant_pot/")
    response.raise_for_status()
except requests.RequestException as e:
    print(f"Failed to get price data: {e}")
    sys.exit(1)

soup = BeautifulSoup(response.text, "html.parser")

# price_whole = soup.select_one("span.a-price-whole")
# price_fraction = soup.select_one("span.a-price-fraction")
# price = float(price_whole.text.strip() + price_fraction.text.strip())

price = soup.find(class_="a-offscreen").get_text()
price = float(price.split("$")[1])
print(price)
