from mail import Mail
from track import get_prices
from dotenv import load_dotenv

load_dotenv()

email = Mail()
product_data = get_prices()

if not product_data:
    print("Product data is empty")
    exit()

for product in product_data:
    if product["price"] <= product["preferred_price"]:
        email.send_email(product)

