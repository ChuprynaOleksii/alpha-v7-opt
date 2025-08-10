import json
from datetime import datetime, timedelta
from logger import log_trade

def load_positions():
    try:
        with open("positions.json", "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def get_trade_log_last_24h():
    try:
        with open("trade_log.txt", "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        return "❗️Лог угод відсутній."

    now = datetime.utcnow()
    last_24h = now - timedelta(hours=24)
    relevant_lines = []

    for line in lines:
        try:
            timestamp = datetime.strptime(line[:19], "%Y-%m-%d %H:%M:%S")
            if timestamp >= last_24h:
                relevant_lines.append(line.strip())
        except ValueError:
            continue

    return "\n".join(relevant_lines) if relevant_lines else "📉 Угод за останні 24 години не було."

def system_check():
    active_positions = load_positions()
    last_24h_trades = get_trade_log_last_24h()

    status = "✅ Система активна\n"
    status += f"📌 Активні позиції: {len(active_positions)}\n"
    if active_positions:
        for symbol, data in active_positions.items():
            status += f"🔸 {symbol.upper()} | {data['direction']} @ {data['entry_price']}\n"

    status += "\n📈 Угоди за останні 24 години:\n"
    status += last_24h_trades

    log_trade("TEST", "Системна перевірка виконана")
    return status

def check_system_health():
    return system_check()