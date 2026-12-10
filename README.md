# Market Tracker

Instalación: `pip install -r requirements.txt`

Ejecución: `python main.py`

Configura `ALIASES` en `config.py`. Cada ejecución realiza una consulta y termina.
El histórico se guarda en data/prices.json con timestamps UTC de recogida.
ORO y PLATA son futuros en USD por onza troy; los demás activos cotizan en EUR.
Los errores de consulta se guardan como null. Ejecuta una sola instancia a la vez.

## GitHub Actions

El flujo **Market Tracker** se programa cada cinco minutos en la rama predeterminada. También puedes lanzarlo manualmente desde **Actions → Market Tracker → Run workflow**.

Para recibir alertas en Telegram, añade `TELEGRAM_BOT_TOKEN` y `TELEGRAM_CHAT_ID` como secretos del repositorio en **Settings → Secrets and variables → Actions**. Los JSON actualizados se pueden descargar desde el artefacto `market-data` de cada ejecución. Cada ejecución parte de los archivos de la rama y conserva sus resultados por separado.

## Alertas
Configura ALERTS en config.py por alias; None desactiva la alerta. Se registra cada precio estrictamente inferior al umbral en data/alerts.json, con el mismo timestamp UTC de prices.json. Los umbrales usan la moneda original (oro y plata en USD). Los precios no disponibles no generan alertas.

## Telegram
Crea un bot con @BotFather, abre su chat y pulsa Iniciar. Envía un mensaje al bot y consulta getUpdates de la API para obtener message.chat.id. No compartas el token.

Puedes definir `TELEGRAM_BOT_TOKEN` y `TELEGRAM_CHAT_ID` como cadenas en un archivo local `config_example.py` junto a `config.py`. Al arrancar, el bot carga esos valores en el entorno del proceso. Las variables ya definidas en el entorno tienen prioridad.

Linux/macOS:
```bash
export TELEGRAM_BOT_TOKEN='TU_TOKEN'
export TELEGRAM_CHAT_ID='TU_CHAT_ID'
python main.py
```
PowerShell:
```powershell
$env:TELEGRAM_BOT_TOKEN='TU_TOKEN'
$env:TELEGRAM_CHAT_ID='TU_CHAT_ID'
python main.py
```
Desactiva TELEGRAM_ENABLED en config.py si no quieres notificaciones. Se envía un mensaje por activo y consulta bajo el umbral. Los errores de envío no eliminan las alertas guardadas; no hay reintentos automáticos.
