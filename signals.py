import time
import pandas as pd
from strategy import calculate_indicators, generate_signal
from bybit_api import get_klines
from executor import execute_trade
from logger import log_message

SYMBOL = "BTCUSDT"
INTERVAL = "15m"
LIMIT = 200

def check_signals():
    try:
        df = get_klines(symbol=SYMBOL, interval=INTERVAL, limit=LIMIT)
        if df is None or df.empty:
            log_message("❌ Дані не отримано з біржі.")
            return

        df = calculate_indicators(df)
        signal_data = generate_signal(df)

        if signal_data:
            log_message(f"📡 Сигнал виявлено: {signal_data}")
            execute_trade(signal_data, SYMBOL)
        else:
            log_message("ℹ️ Сигналів не виявлено.")
    except Exception as e:
        log_message(f"❗ Помилка під час перевірки сигналів: {e}")

def start_signal_loop():
    log_message("✅ Старт перевірки сигналів (кожні 5 хв)...")
    while True:
        check_signals()
        time.sleep(300)  # 5 хвилин