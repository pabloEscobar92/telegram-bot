import json
import math
from datetime import datetime, timezone
import yfinance as yf


def get_prices(aliases):
    prices = {}
    for alias, symbol in aliases.items():
        try:
            price = float(yf.Ticker(symbol).fast_info['last_price'])
            if not math.isfinite(price):
                raise ValueError('Precio no disponible')
            prices[alias] = price
        except Exception as exc:
            print(f'Error consultando {alias}: {exc}')
            prices[alias] = None
    return prices


def save_prices(prices, data_file):
    data_file.parent.mkdir(parents=True, exist_ok=True)
    if data_file.exists():
        with data_file.open('r', encoding='utf-8') as file:
            data = json.load(file)
    else:
        data = {}
    timestamp = datetime.now(timezone.utc).isoformat()
    data[timestamp] = prices
    temp_file = data_file.with_suffix('.tmp')
    with temp_file.open('w', encoding='utf-8') as file:
        json.dump(data, file, indent=4, allow_nan=False)
    temp_file.replace(data_file)
    return timestamp


def update(aliases, data_file):
    prices = get_prices(aliases)
    timestamp = save_prices(prices, data_file)
    print(f'[{timestamp}] {prices}')
    return prices
