from functools import partial
from telegram.notifier import notify_alerts
from config import TELEGRAM_ENABLED, TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID
from config import ALIASES, DATA_FILE, ALERTS, ALERTS_FILE
from providers import yahoo_finance


def main():
    notifier = partial(notify_alerts, enabled=TELEGRAM_ENABLED,
                       token=TELEGRAM_BOT_TOKEN, chat_id=TELEGRAM_CHAT_ID)
    yahoo_finance.update(ALIASES, DATA_FILE, ALERTS, ALERTS_FILE, on_alert=notifier)


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('\nServicio detenido.')
