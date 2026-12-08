import time
from config import ALIASES, FREQUENCY, DATA_FILE, ALERTS, ALERTS_FILE
from providers import yahoo_finance


def main():
    if FREQUENCY <= 0:
        raise ValueError('FREQUENCY debe ser positiva')
    while True:
        start = time.monotonic()
        yahoo_finance.update(ALIASES, DATA_FILE, ALERTS, ALERTS_FILE)
        time.sleep(max(0, FREQUENCY - (time.monotonic() - start)))


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('\nServicio detenido.')
