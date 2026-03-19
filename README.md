# Coffee Consumption Report

Утилита для анализа трат студентов на кофе во время сессии. 
Поддерживает расширение через систему плагинов-отчетов.

## Требования
- Python 3.8+
- Зависимости: `tabulate`, `pytest` (для тестов)

## Запуск
Для формирования отчета по медианным тратам используйте команду:
```bash
python main.py --files data/math.csv data/physics.csv data/programming.csv --report median-coffee

```

Для запуска тестов
```bash
python -m pytest
```