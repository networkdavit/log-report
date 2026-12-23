# log_report.py — исходная версия, полученная от коллеги
import sys

log_path = sys.argv[1]
threshold = int(sys.argv[2])
error_count = 0
errors_by_host = {}
with open(log_path, encoding="utf-8") as log_file:
    for log_line in log_file:
        if "ERROR" in log_line:
            error_count += 1
            host = log_line.split()[1]
            errors_by_host[host] = errors_by_host.get(host, 0) + 1

print("Всего ошибок:", error_count)
print("По хостам:", errors_by_host)

if error_count > threshold:
    print("ВНИМАНИЕ: порог превышен")
