"""Оповещения администратора в Telegram."""
TELEGRAM_RETRIES = 3


def alert_text(server, metric, value, limit):
    return f"{server}: {metric}={value} (порог {limit})"


def alert_subject(server, metric):
    return f"[ALERT] {server} {metric}"
