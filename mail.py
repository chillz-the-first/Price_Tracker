import os
import smtplib
from email.message import EmailMessage


class Mail:
    def __init__(self):
        self.sender_email = os.getenv("SENDER_EMAIL")
        self.recipient_email = os.getenv("RECIPIENT_EMAIL")
        self.password = os.getenv("PASSWORD")
        # self.server = os.environ['SMTP_SERVER']
        self.smtp_server = os.environ.get('SMTP_SERVER', 'smtp.gmail.com')

    def send_email(self, product):
        print("Sending an email")

        if not self.sender_email or not self.password:
            print("CRITICAL: Email credentials are missing in .env")
            return

        body = f"Good news!!\n {product["product_title"]} is now available on {product["url"]} at {product["price"]}"

        try:
            with smtplib.SMTP(self.smtp_server, port=587) as connection:
                connection.starttls()
                connection.login(self.sender_email, self.password)

                msg = EmailMessage()
                msg.set_content(body)
                msg['Subject'] = "Amazon Price Tracker"
                msg['From'] = self.sender_email
                msg['To'] = self.recipient_email

                connection.send_message(msg)
                print("Email sent")
        except smtplib.SMTPAuthenticationError:
            print("Auth failed — are you using a Gmail App Password, not your normal password?")
        except Exception as e:
            print(f"Email error: {e}")

