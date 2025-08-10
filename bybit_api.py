import requests
import time

BASE_URL = "https://api.bybit.com"

def get_klines(symbol="BTCUSDT", interval="15", limit=200):
    """
    Отримати свічки з Bybit Spot API
    :param symbol: торговий інструмент, наприклад "BTCUSDT"
    :param interval: таймфрейм у хвилинах (наприклад, "15")
    :param limit: кількість свічок (макс. 200)
    :return: список свічок [timestamp, open, high, low, close, volume]
    """
    endpoint = "/v5/market/kline"
    params = {
        "category": "spot",
        "symbol": symbol,
        "interval": interval,
        "limit": limit
    }

    try:
        response = requests.get(BASE_URL + endpoint, params=params)
        response.raise_for_status()
        data = response.json()
        if data["retCode"] != 0:
            print("Помилка від API:", data)
            return []

        return [
            [
                int(c[0]),             # timestamp
                float(c[1]),           # open
                float(c[2]),           # high
                float(c[3]),           # low
                float(c[4]),           # close
                float(c[5])            # volume
            ]
            for c in data["result"]["list"]
        ][::-1]  # Відсортувати від старішої до новішої

    except requests.exceptions.RequestException as e:
        print(f"[API] Помилка при запиті: {e}")
        return []

    except Exception as e:
        print(f"[API] Загальна помилка: {e}")
        return []