# app/report.py
# Нумерация строк в traceback соответствует этому файлу:
# строка 13 — возврат словаря в parse_line,
# строка 19 — вызов parse_line внутри count_errors.

def load_lines(path):
    with open(path, encoding="utf-8") as f:
        return f.readlines()


def parse_line(line):
    parts = line.split(" ")
    return {"time": parts[0], "level": parts[1], "code": int(parts[2])}


def count_errors(path):
    total = 0
    for line in load_lines(path):
        row = parse_line(line)
        if row["level"] == "ERROR":
            total += 1
    return total
