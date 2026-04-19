from datetime import datetime
from application.salary import calculate_salary
from application.db.people import get_employees
from art import tprint  # Импортируем функцию из установленного пакета

def main():
    # Красивый заголовок из пакета art
    tprint("Accounting")

    current_date = datetime.now().strftime("%d.%m.%Y")
    print(f"--- Отчет за {current_date} ---")

    calculate_salary()
    get_employees()

if __name__ == '__main__':
    main()
