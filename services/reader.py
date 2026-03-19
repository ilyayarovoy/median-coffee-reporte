import csv


def read_files(file_paths):
    rows = []

    for path in file_paths:
        try:
            with open(path, newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                rows.extend(reader)
        except FileNotFoundError:
            raise FileNotFoundError(f"File not found: {path}")

    return rows