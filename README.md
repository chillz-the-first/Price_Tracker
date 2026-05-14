# 🛒 Amazon Price Tracker

Automatically track Amazon product prices and get an email alert the moment a product drops to your target price. Built with Python, BeautifulSoup, and Gmail.

---

## How It Works

1. You add the Amazon product URLs and your target prices to `track.py`
2. Run the script (manually or on a schedule)
3. It scrapes the current price for each product
4. If the price is at or below your target, it sends you an email alert

---

## Project Structure

```
├── main.py       # Entry point — runs the tracker and triggers email alerts
├── track.py      # Scrapes Amazon product pages and returns current prices
├── mail.py       # Handles composing and sending the price alert email
├── .env          # Your private credentials (you create this — see Setup)
└── README.md
```

---

## Requirements

- Python 3.8+
- A Gmail account with an **App Password** enabled (see Setup)

Install the dependencies:

```bash
pip install requests beautifulsoup4 python-dotenv
```

---

## Setup

### Step 1 — Create your `.env` file

Create a file called `.env` in the project root and add your credentials:

```
SENDER_EMAIL=your_gmail@gmail.com
RECIPIENT_EMAIL=your_gmail@gmail.com
PASSWORD=your_app_password_here
SMTP_SERVER=smtp.gmail.com
```

> `SENDER_EMAIL` and `RECIPIENT_EMAIL` can be the same address — you'll just email yourself.

### Step 2 — Generate a Gmail App Password

Gmail requires an **App Password** for third-party scripts — your normal Gmail password will not work.

1. Go to your [Google Account](https://myaccount.google.com/)
2. Navigate to **Security → 2-Step Verification** (must be enabled first)
3. Scroll down to **App Passwords**
4. Select app: **Mail**, select device: **Other (custom name)** → name it "Price Tracker"
5. Copy the 16-character password Google generates and paste it as your `PASSWORD` in `.env`

### Step 3 — Add products to track

Open `track.py` and add your products to the `PRODUCTS` list. Each entry is a `(url, target_price)` pair:

```python
PRODUCTS = [
    ("https://www.amazon.com/dp/B075CYMYK6?psc=1", 1200),
    ("https://www.amazon.com/dp/ANOTHER_PRODUCT", 800),
]
```

The target price should match **whatever currency Amazon shows you** — the tracker scrapes and compares the price as-is from the page.

---

## Usage

Run the tracker from your terminal:

```bash
python main.py
```

### Example output

When a product hasn't hit the target yet:
```
'Instant Pot Duo Plus 9-in-1 Electric Pressure Cooker' is ZAR 1,312.90 — not at target yet (ZAR 1200)
```

When a product hits the target, an email is sent:
```
✅ Price alert sent for 'Instant Pot Duo Plus 9-in-1 Electric Pressure Cooker'
```

### Email alert preview

```
Subject: Amazon Price Tracker: 🎉 Price Alert

Good news!!

Instant Pot Duo Plus 9-in-1 Electric Pressure Cooker has dropped to your target price!
Current price:     R1,149.00
Your target price: R1,200.00

Buy it here: https://www.amazon.com/dp/B075CYMYK6
```

---

## Running on a Schedule

To have the tracker check prices automatically, you can schedule it to run daily.

**Mac / Linux — using `cron`:**

```bash
# Open crontab
crontab -e

# Run every day at 9am
0 9 * * * /usr/bin/python3 /path/to/your/project/main.py
```

**Windows — using Task Scheduler:**

1. Open **Task Scheduler** and click **Create Basic Task**
2. Set the trigger to **Daily** at your preferred time
3. Set the action to run `python main.py` from your project folder

---

## Notes

- **Amazon may block requests** — the tracker uses a real browser User-Agent to reduce this, but Amazon can still return incomplete pages occasionally. If prices aren't being found, try running again.
- **Keep `.env` private** — never commit this file to GitHub. Add it to your `.gitignore`:
  ```
  .env
  ```
- **Currency depends on your network** — depending on your location, Amazon may show prices in USD or your local currency. Make sure your target prices match the currency Amazon is showing you.

---

## Built With

- [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/) — HTML scraping
- [Requests](https://requests.readthedocs.io/) — HTTP requests
- [python-dotenv](https://pypi.org/project/python-dotenv/) — loading credentials from `.env`
- [smtplib](https://docs.python.org/3/library/smtplib.html) — sending emails via Gmail (built into Python)