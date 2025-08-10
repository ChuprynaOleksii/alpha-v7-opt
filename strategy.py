import pandas as pd
import numpy as np

def calculate_indicators(df):
    df['ema_fast'] = df['close'].ewm(span=10, adjust=False).mean()
    df['ema_slow'] = df['close'].ewm(span=21, adjust=False).mean()
    df['ema_200'] = df['close'].ewm(span=200, adjust=False).mean()

    df['atr'] = df['high'].rolling(14).max() - df['low'].rolling(14).min()
    df['volume_ma'] = df['volume'].rolling(window=20).mean()

    df['impulse'] = (df['ema_fast'] > df['ema_slow']) & (df['ema_slow'] > df['ema_200'])
    df['downtrend'] = (df['ema_fast'] < df['ema_slow']) & (df['ema_slow'] < df['ema_200'])

    return df

def check_signal(df):
    df = calculate_indicators(df)
    latest = df.iloc[-1]
    previous = df.iloc[-2]

    # Long conditions
    long_signal = (
        latest['impulse'] and
        latest['volume'] > latest['volume_ma'] * 1.2 and
        previous['close'] < previous['ema_fast'] and latest['close'] > latest['ema_fast']
    )

    # Short conditions
    short_signal = (
        latest['downtrend'] and
        latest['volume'] > latest['volume_ma'] * 1.2 and
        previous['close'] > previous['ema_fast'] and latest['close'] < latest['ema_fast']
    )

    signal = None
    if long_signal:
        signal = {
            'side': 'BUY',
            'entry': latest['close'],
            'tp': round(latest['close'] * 1.015, 2),  # dynamic TP 1.5%
            'sl': round(latest['close'] * 0.985, 2),  # dynamic SL 1.5%
        }
    elif short_signal:
        signal = {
            'side': 'SELL',
            'entry': latest['close'],
            'tp': round(latest['close'] * 0.985, 2),  # dynamic TP 1.5%
            'sl': round(latest['close'] * 1.015, 2),  # dynamic SL 1.5%
        }

    return signal