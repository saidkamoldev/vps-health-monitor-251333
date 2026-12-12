"""Сумма нагрузок воркеров должна совпадать с общей нагрузкой плана проверок."""
import sys

from monitor_core import load_weights, plan_load, split_load

total = plan_load(load_weights(), {"http": 3, "ping": 2})
loads = split_load(total, 3)
if sum(loads) != total:
    print(f"ОШИБКА: план {total}, воркерам распределено {sum(loads)}")
    sys.exit(1)
print(f"OK: план {total}, нагрузка воркеров {loads}")
