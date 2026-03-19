# reports/median_coffee.py

from collections import defaultdict
from statistics import median
from reports.base import BaseReport

# reports/median_coffee.py

from collections import defaultdict
from statistics import median
import sys
from reports.base import BaseReport


class MedianCoffeeReport(BaseReport):
    def build(self, rows):
        student_data = defaultdict(list)

        for row_index, row in enumerate(rows, start=1):
            try:
                student = row["student"]
                # Пробуем конвертировать в число
                coffee = float(row["coffee_spent"])
                student_data[student].append(coffee)
            except (ValueError, TypeError):
                # Если данные битые, выводим предупреждение и идем дальше
                # Использование sys.stderr — хороший тон для логов/ошибок
                print(
                    f"Warning: Invalid data at row {row_index}. "
                    f"Value '{row.get('coffee_spent')}' is not a number. Skipping...",
                    file=sys.stderr
                )
                continue
            except KeyError as e:
                print(f"Error: Missing column {e} at row {row_index}.", file=sys.stderr)
                continue

        result = []

        for student, values in student_data.items():
            # На случай, если у студента были только битые данные и список пуст
            if not values:
                continue

            result.append({
                "student": student,
                "median_coffee": int(median(values))
            })

        # Сортировка по убыванию трат
        result.sort(key=lambda x: x["median_coffee"], reverse=True)

        return result