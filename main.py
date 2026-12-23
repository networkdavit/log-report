# main.py
from app.report import count_errors

if __name__ == "__main__":
    print(count_errors("data/app.log"))
