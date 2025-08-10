# utils.py

import time
import logging
from datetime import datetime
from config import TRADE_SYMBOL

def retry_request(func, retries=3, delay=2):
    """Повтор запиту з паузою у разі помилки."""
    for attempt in range(retries):
        try:
            return func()
        except Exception as e:
            logging.warning(f"[RETRY] Помилка спроби {attempt+1}: {e}")
            time.sleep(delay)
    raise Exception(f"[FAILED] Не вдалося після {retries} спроб.")

def calculate_dynamic_tp_sl(entry_price: float, volatility: float):
    """
    Розрахунок TP/SL на основі волатильності.
    Наприклад, на 1.5x волатильність як TP, і 1.0x як SL.
    """
    tp = entry_price * (1 + 1.5 * volatility)
    sl = entry_price * (1 - 1.0 * volatility)
    return round(tp, 4), round(sl, 4)

def format_pnl(pnl: float):
    return f"{'+' if pnl >= 0 else '-'}{abs(pnl):.2f}$"

def format_trade_entry(position_type: str, price: float, volume: float):
    return f"🔹 Відкрито {position_type} позицію по {TRADE_SYMBOL}\n📈 Ціна входу: {price}\n💰 Обʼєм: {volume}"

def format_trade_close(pnl: float, entry: float, exit: float):
    return (
        f"🔸 Закрито позицію по {TRADE_SYMBOL}\n"
        f"📉 Entry: {entry}, Exit: {exit}\n"
        f"📊 PNL: {format_pnl(pnl)}"
    )

def current_utc_time():
    return datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")