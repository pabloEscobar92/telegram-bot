import json
from urllib.request import Request, urlopen


def notify_alerts(alerts, timestamp, enabled, token, chat_id):
    if not enabled:
        return
    if not token or not chat_id:
        print('Telegram: faltan credenciales.')
        return
    for alias, alert in alerts.items():
        price, threshold = alert['price'], alert['threshold']
        currency = 'USD' if alias in ('ORO', 'PLATA') else 'EUR'
        variation = f'\nVariación: {(price / threshold - 1) * 100:.2f}%' if threshold else ''
        message = (f'🚨 ALERTA DE PRECIO\nActivo: {alias}\n'
                   f'Precio actual: {price:.2f} {currency}\n'
                   f'Umbral: {threshold:.2f} {currency}{variation}\n'
                   f'Fecha: {timestamp} (UTC)')
        try:
            request = Request(
                f'https://api.telegram.org/bot{token}/sendMessage',
                data=json.dumps({'chat_id': chat_id, 'text': message}).encode('utf-8'),
                headers={'Content-Type': 'application/json'}, method='POST')
            with urlopen(request, timeout=10) as response:
                if not json.load(response).get('ok'):
                    raise RuntimeError('Telegram rechazó el mensaje')
            print(f'Telegram: alerta enviada para {alias}')
        except Exception as exc:
            # No imprimir URLs ni tokens en los errores.
            print(f'Telegram: error enviando {alias} ({type(exc).__name__})')
