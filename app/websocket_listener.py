import json
import time
import csv
import threading
import os
from datetime import datetime


running = True
CSV_PATH = "app/data/websocket_data.csv"


def init_csv():
    os.makedirs("app/data", exist_ok=True)

    if not os.path.exists(CSV_PATH):
        with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                "date",
                "time",
                "timestamp",
                "channel",
                "symbol",
                "market",
                "price",
                "ask_price",
                "bid_price"
            ])


def websocket_loop(driver):
    global running
    print("🟢 Capturando WebSocket...")

    init_csv()

    while running:
        try:
            # 🔥 Puxa os logs de performance do Chrome
            logs = driver.get_log("performance")

            for entry in logs:
                message = json.loads(entry["message"])["message"]

                method = message.get("method")

                # 📥 Mensagens RECEBIDAS do WebSocket
                if method == "Network.webSocketFrameReceived":
                    payload = message["params"]["response"].get("payloadData")

                    if not payload:
                        continue

                    process_payload(payload)

            time.sleep(0.2)

        except Exception as e:
            print("❌ Erro no listener WS:", e)


def process_payload(payload: str):
    """
    Trata o payload do WebSocket no formato:
    {
      event: "...",
      channel: "...",
      data: "{ JSON STRING }"
    }
    """
    try:
        outer = json.loads(payload)
    except json.JSONDecodeError:
        return

    channel = outer.get("channel")
    data_raw = outer.get("data")

    if not channel or not data_raw:
        return

    try:
        data = json.loads(data_raw)
    except json.JSONDecodeError:
        return
    
    ts = data.get("timestamp")
    if not ts:
        return
    
    dt = datetime.fromtimestamp(ts / 1000)

    date_str = dt.strftime("%Y-%m-%d")
    time_str = dt.strftime("%H:%M:%S")

    # 🔎 LOG NO TERMINAL (mantido)
    print("📡 Canal:", channel)
    print("📅 Date:", date_str)
    print("⏰ Time:", time_str)
    print("💰 Preço:", data.get("price"))
    print("📈 Ask:", data.get("ask_price"))
    print("📉 Bid:", data.get("bid_price"))
    print("-" * 50)

    # 💾 Salvando no CSV
    save_to_csv(date_str, time_str, channel, data)


def save_to_csv(date_str, time_str, channel: str, data: dict):
    with open(CSV_PATH, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            date_str,
            time_str,
            data.get("timestamp"),
            channel,
            data.get("sym"),
            data.get("market"),
            data.get("price"),
            data.get("ask_price"),
            data.get("bid_price")
        ])


def wait_for_exit():
    global running
    input("Pressione ENTER para encerrar...\n")
    running = False
    print("🛑 Encerrando captura WS...")
