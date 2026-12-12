"""Планировщик проверок системы мониторинга VPS-серверов."""
import csv


def load_weights(path="check_weights.csv"):
    with open(path, encoding="utf-8") as f:
        return {row["check"]: int(row["weight"]) for row in csv.DictReader(f)}


def plan_load(weights, plan):
    return sum(weights[check] * count for check, count in plan.items())


def split_load(total, workers):
    share, rest = divmod(total, workers)
    return [share + 1 if i < rest else share for i in range(workers)]


def format_worker(number, load):
    """Строка отчёта для одного воркера."""
    return f"Воркер {number}: {load} усл. ед."

def round_load(load):
    """Округляет нагрузку воркера вверх до 5 единиц."""
    return (load + 4) // 5 * 5
