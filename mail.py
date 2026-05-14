import os
import smtplib
from email.message import EmailMessage


class Mail:
    def __init__(self):
        self.sender_email = os.getenv("SENDER_EMAIL")
        self.recipient_email = os.getenv("RECIPIENT_EMAIL")
        self.password = os.getenv("PASSWORD")
        self.smtp_server = os.environ.get('SMTP_SERVER', 'smtp.gmail.com')

    def send_email(self, product):
        print("Sending an email")

        if not all([self.sender_email, self.recipient_email, self.password]):
            print("CRITICAL: Email credentials are missing in .env")
            return

        body = (f"Good news!!\n\n"
                f"{product['product_title']} has dropped to your target price!\n"
                f"Current price: R{product['price']}\n"
                f"Your target price: R{product['preferred_price']}\n\n"
                f"Buy it here: {product['url']}")

        msg = EmailMessage()
        msg.set_content(body)
        msg['Subject'] = "Amazon Price Tracker: 🎉 Price Alert"
        msg['From'] = self.sender_email
        msg['To'] = self.recipient_email

        try:
            with smtplib.SMTP(self.smtp_server, port=587) as connection:
                connection.starttls()
                connection.login(self.sender_email, self.password)
                connection.send_message(msg)
                print("Price alert sent")
        except smtplib.SMTPAuthenticationError:
            print("Auth failed — are you using a Gmail App Password, not your normal password?")
        except Exception as e:
            print(f"Email error: {e}")

