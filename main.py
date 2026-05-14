from mail import Mail
from track import get_prices
from dotenv import load_dotenv

load_dotenv()

def main():
    email = Mail()
    product_data = get_prices()

    if not product_data:
        print("Product data is empty")
        return

    for product in product_data:
        if product["price"] <= product["preferred_price"]:
            email.send_email(product)
        else:
            print(f"'{product['product_title']}' is ZAR {product['price']} — not at target yet (ZAR {product['preferred_price']})")

if __name__ == "__main__":
    main()


