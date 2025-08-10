import json
import os
from datetime import datetime
from strategy import AlphaV7OPT
from bybit_api import get_klines
from utils import log_trade, load_positions, save_positions, format_trade_message

POSITIONS_FILE = "positions.json"
TRADE_LOG = "trade_log.txt"

def check_signals():
    symbol = "BTCUSDT"
    timeframe = "15"  # 15m
    klines = get_klines(symbol=symbol, interval=timeframe)

    if not klines or len(klines) < 50:
        print("[SIGNAL] Недостатньо даних для перевірки сигналу.")
        return None

    signal = AlphaV7OPT(klines)

    if signal:
        now = datetime.utcnow()
        action = signal  # 'LONG' або 'SHORT'

        trade = {
            "timestamp": now.strftime("%Y-%m-%d %H:%M:%S"),
            "symbol": symbol,
            "action": action,
            "price": klines[-1][4],  # close price
        }

        log_trade(trade, TRADE_LOG)

        positions = load_positions(POSITIONS_FILE)
        positions.append(trade)
        save_positions(positions, POSITIONS_FILE)

        print(f"[SIGNAL] Відкрито позицію: {trade}")
        return format_trade_message(trade)
    else:
        print("[SIGNAL] Сигналів немає.")
        return None


def get_open_positions():
    return load_positions(POSITIONS_FILE)