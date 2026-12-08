from pathlib import Path

ALIASES = {'BTC': 'BTC-EUR', 'ETH': 'ETH-EUR', 'ORO': 'GC=F', 'PLATA': 'SI=F', 'VWCE': 'VWCE.DE', 'SXR8': 'SXR8.DE'}
FREQUENCY = 60  # Segundos
DATA_FILE = Path(__file__).parent / 'data' / 'prices.json'
