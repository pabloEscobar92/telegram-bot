from pathlib import Path

ALIASES = {'BTC': 'BTC-EUR', 'ETH': 'ETH-EUR', 'ORO': 'GC=F', 'PLATA': 'SI=F', 'VWCE': 'VWCE.DE', 'SXR8': 'SXR8.DE'}
FREQUENCY = 60  # Segundos
DATA_FILE = Path(__file__).parent / 'data' / 'prices.json'

ALERTS = {
    'BTC': 30000,
    'ETH': None,
    'ORO': None,
    'PLATA': None,
    'VWCE': None,
    'SXR8': None,
}
ALERTS_FILE = DATA_FILE.with_name('alerts.json')

# Credenciales desde variables de entorno (no guardar secretos en Git).
import os
TELEGRAM_ENABLED = True
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN', '')
TELEGRAM_CHAT_ID = os.getenv('TELEGRAM_CHAT_ID', '')
