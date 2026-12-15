from logs_config import logs
import websocket, logging, json
from dotenv import load_dotenv
from telegram_bot import send_btc_update

last_price = None
inc = 0
dec = 0


def Binance_Stream():
    logs()
    load_dotenv()
    try:

        url = "wss://data-stream.binance.vision/ws/btcusdt@trade"

        def On_message(
            ws,
            data,
        ):
            try:
                if data:
                    btc_data = json.loads(data)
                    if not btc_data:
                        return
                    price = float(btc_data.get("p"))
                    global last_price, inc, dec
                    if last_price is None:
                        last_price = price
                        return
                    change = ((price - last_price) / last_price) * 100
                    THRESHOLD = 0.5
                    if change > 0 and change > inc:
                        send_btc_update(
                            f"btc increased From {inc:.4f}% -> {change:.4f}%"
                        )
                        inc = change
                    elif change < 0 and change < dec:
                        send_btc_update(
                            f"Btc Decrease From {dec:.4f}% to {change:.4f}%"
                        )
                        dec = change
                    last_price = price
                    return
                logging.warning("No data Returned From Socket...")
                return
            except Exception:
                logging.exception("on Message error")
                return

        def on_Open(ws):
            logging.info("Connected to Binance")
            return

        def on_close(ws, status_code, *args):
            logging.info(f"socket close with status:{status_code}")
            return

        def on_error(ws, exception):
            logging.exception("socket error report")

        ws = websocket.WebSocketApp(
            url=url,
            on_open=on_Open,
            on_message=On_message,
            on_error=on_error,
            on_close=on_close,
        )
        ws.run_forever()
    except Exception:
        logging.exception("error with Socket")
        return False


if __name__ == "__main__":
    Binance_Stream()
