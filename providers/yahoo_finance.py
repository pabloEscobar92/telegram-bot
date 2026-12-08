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


def save_prices(prices, data_file, timestamp=None):
    data_file.parent.mkdir(parents=True, exist_ok=True)
    if data_file.exists():
        with data_file.open('r', encoding='utf-8') as file:
            data = json.load(file)
    else:
        data = {}
    
    data[timestamp] = prices
    temp_file = data_file.with_suffix('.tmp')
    with temp_file.open('w', encoding='utf-8') as file:
        json.dump(data, file, indent=4, allow_nan=False)
    temp_file.replace(data_file)
    return timestamp


def check_alerts(prices, alerts):
    return {
        alias: {
            'alert': 'PRICE_BELOW_THRESHOLD',
            'threshold': threshold,
            'price': prices[alias],
        }
        for alias, threshold in alerts.items()
        if threshold is not None and prices.get(alias) is not None
        and prices[alias] < threshold
    }


def update(aliases, data_file, alerts, alerts_file, on_alert=None):
    prices = get_prices(aliases)
    timestamp = timestamp or datetime.now(timezone.utc).isoformat()
    #save_prices(prices, data_file, timestamp)
    triggered = check_alerts(prices, alerts)
    if triggered:
        save_prices(triggered, alerts_file, timestamp)
        print(f'[{timestamp}] ALERTAS: {triggered}')
        if on_alert is not None:
            on_alert(triggered, timestamp)
    print(f'[{timestamp}] {prices}')
    return prices
