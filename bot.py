import requests
import time
from telegram import Bot
from datetime import datetime

# ===== CONFIG =====
BOT_TOKEN = "YOUR_BOT_TOKEN"
CHAT_ID = "YOUR_CHAT_ID"

# 👉 District IPL page (update if needed)
URL = "https://www.district.in/events/ipl"

CHECK_INTERVAL = 5  # seconds (FAST ⚡)

KEYWORDS = [
    "book now",
    "buy tickets",
    "tickets available",
    "grab tickets"
]

bot = Bot(token=BOT_TOKEN)

# ===== FUNCTIONS =====
def send_alert(message):
    try:
        bot.send_message(chat_id=CHAT_ID, text=message)
        print("✅ Alert sent")
    except Exception as e:
        print("Telegram error:", e)

def check_tickets():
    try:
        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        res = requests.get(URL, headers=headers, timeout=10)
        html = res.text.lower()

        for keyword in KEYWORDS:
            if keyword in html:
                return True

        return False

    except Exception as e:
        print("Error checking:", e)
        return False

# ===== MAIN LOOP =====
def run():
    print("🚀 Bot started at", datetime.now())

    notified = False

    while True:
        try:
            print("🔍 Checking...", datetime.now())

            available = check_tickets()

            if available and not notified:
                send_alert("🔥 IPL Tickets LIVE!\n" + URL)
                notified = True

            elif not available:
                notified = False

            time.sleep(CHECK_INTERVAL)

        except Exception as e:
            print("Loop error:", e)
            time.sleep(3)

# ===== AUTO-RESTART =====
while True:
    try:
        run()
    except Exception as e:
        print("Restarting bot due to:", e)
        time.sleep(5)