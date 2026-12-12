"""Задержка повторного оповещения."""


def escalation_delay(minutes, percent=50):
    return minutes * percent // 100
