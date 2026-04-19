import requests
import os

BOT_TOKEN = os.environ.get("BOT_TOKEN", "NOT_SET").strip()
CHAT_ID = os.environ.get("CHAT_ID", "NOT_SET").strip()
MESSAGE = os.environ.get("MESSAGE", "💊 Nhắc nhở uống vitamin của bạn nhé! 🌿").strip()

print(f"Token length: {len(BOT_TOKEN)}")
print(f"CHAT_ID: {CHAT_ID}")

def send_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    response = requests.post(url, data={
        "chat_id": CHAT_ID,
        "text": text,
        "parse_mode": "HTML"
    })
    print(response.json())

send_message(MESSAGE)
