import time
from functools import partial
from telegram.notifier import notify_alerts
from config import TELEGRAM_ENABLED, TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID
from config import ALIASES, FREQUENCY, DATA_FILE, ALERTS, ALERTS_FILE
from providers import yahoo_finance


def main():
    if FREQUENCY <= 0:
        raise ValueError('FREQUENCY debe ser positiva')
    notifier = partial(notify_alerts, enabled=TELEGRAM_ENABLED,
                       token=TELEGRAM_BOT_TOKEN, chat_id=TELEGRAM_CHAT_ID)
    while True:
        start = time.monotonic()
        yahoo_finance.update(ALIASES, DATA_FILE, ALERTS, ALERTS_FILE, on_alert=notifier)
        time.sleep(max(0, FREQUENCY - (time.monotonic() - start)))


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('\nServicio detenido.')
