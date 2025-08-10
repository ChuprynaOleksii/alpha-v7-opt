# report_generator.py

import os
import json
from datetime import datetime
from logger import log_trade

REPORTS_DIR = "reports"

def generate_monthly_report():
    try:
        with open("trade_log.txt", "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        return "⛔️ Лог угод не знайдено."

    now = datetime.utcnow()
    current_month = now.strftime("%Y-%m")
    monthly_trades = []

    for line in lines:
        try:
            timestamp_str = line[:19]
            timestamp = datetime.strptime(timestamp_str, "%Y-%m-%d %H:%M:%S")
            if timestamp.strftime("%Y-%m") == current_month:
                monthly_trades.append(line.strip())
        except ValueError:
            continue

    if not monthly_trades:
        return "📭 Угод у цьому місяці ще не було."

    long_trades = [l for l in monthly_trades if "LONG" in l]
    short_trades = [l for l in monthly_trades if "SHORT" in l]
    win_trades = [l for l in monthly_trades if "result: PROFIT" in l]
    loss_trades = [l for l in monthly_trades if "result: LOSS" in l]

    report = f"📅 Звіт за {current_month}\n"
    report += f"• Всього угод: {len(monthly_trades)}\n"
    report += f"• LONG: {len(long_trades)} | SHORT: {len(short_trades)}\n"
    report += f"• Профітних: {len(win_trades)} | Збиткових: {len(loss_trades)}\n"
    report += f"• Win-rate: {round((len(win_trades) / len(monthly_trades)) * 100, 2)}%\n"

    os.makedirs(REPORTS_DIR, exist_ok=True)
    filename = f"{REPORTS_DIR}/monthly_report_{current_month}.txt"
    with open(filename, "w") as file:
        file.write("\n".join(monthly_trades))

    log_trade(f"[REPORT] Місячний звіт збережено: {filename}")
    return report