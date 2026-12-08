# Market Tracker

Instalación: `pip install -r requirements.txt`

Ejecución: `python main.py`

Configura FREQUENCY (segundos) y ALIASES en config.py. Detén el proceso con Ctrl+C.
El histórico se guarda en data/prices.json con timestamps UTC de recogida.
ORO y PLATA son futuros en USD por onza troy; los demás activos cotizan en EUR.
Los errores de consulta se guardan como null. Ejecuta una sola instancia a la vez.

## Alertas
Configura ALERTS en config.py por alias; None desactiva la alerta. Se registra cada precio estrictamente inferior al umbral en data/alerts.json, con el mismo timestamp UTC de prices.json. Los umbrales usan la moneda original (oro y plata en USD). Los precios no disponibles no generan alertas.
