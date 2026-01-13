import requests
import time
import os

TOKEN = os.getenv("TOKEN")
WEB_APP_URL = os.getenv("WEB_APP_URL")

API = f"https://api.telegram.org/bot{TOKEN}"
offset = 0

def send_webapp_button(chat_id):
    payload = {
        "chat_id": chat_id,
        "text": "Привет! Нажми кнопку чтобы открыть магазин 👇",
        "reply_markup": {
            "inline_keyboard": [[
                {"text": "Открыть магазин", "web_app": {"url": WEB_APP_URL}}
            ]]
        }
    }
    requests.post(f"{API}/sendMessage", json=payload)

print("Бот запущен. Жду /start...")

while True:
    try:
        r = requests.get(f"{API}/getUpdates", params={"offset": offset, "timeout": 10})
        data = r.json()

        if data.get("ok") and data.get("result"):
            for upd in data["result"]:
                offset = upd["update_id"] + 1

                msg = upd.get("message")
                if not msg:
                    continue

                chat_id = msg["chat"]["id"]
                text = msg.get("text", "")

                print("Получено сообщение:", text)

                if text == "/start":
                    send_webapp_button(chat_id)

    except Exception as e:
        print("Ошибка:", e)


    time.sleep(1)

