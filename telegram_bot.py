import requests, os


def send_btc_update(msg):
    token = os.environ.get("API_KEY")
    user_id = os.environ.get("USER_ID")
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    requests.post(
        url=url,
        data={
            "chat_id": user_id,
            "text": msg,
        },
        timeout=5,
    )
