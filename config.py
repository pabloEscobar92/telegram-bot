import os
from pathlib import Path

ALIASES = {'BTC': 'BTC-EUR', 'ETH': 'ETH-EUR', 'ORO': 'GC=F', 'PLATA': 'SI=F', 'VWCE': 'VWCE.DE', 'SXR8': 'SXR8.DE'}
FREQUENCY = 60  # Segundos
DATA_FILE = Path(__file__).parent / 'data' / 'prices.json'

ALERTS = {
    'BTC': 50000,
    'ETH': None,
    'ORO': None,
    'PLATA': None,
    'VWCE': None,
    'SXR8': None,
}
ALERTS_FILE = DATA_FILE.with_name('alerts.json')

# Carga las credenciales locales antes de leer el entorno.
try:
    import config_example
except ModuleNotFoundError as error:
    if error.name != 'config_example':
        raise
else:
    os.environ.setdefault('TELEGRAM_BOT_TOKEN', config_example.TELEGRAM_BOT_TOKEN)
    os.environ.setdefault('TELEGRAM_CHAT_ID', config_example.TELEGRAM_CHAT_ID)

TELEGRAM_ENABLED = True
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN', '')
TELEGRAM_CHAT_ID = os.getenv('TELEGRAM_CHAT_ID', '')
