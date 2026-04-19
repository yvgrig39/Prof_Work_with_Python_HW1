from datetime import datetime
from application.salary import *
from application.db.people import *

if __name__ == '__main__':
    print(f"Запуск через dirty_main. Дата: {datetime.now()}")
    calculate_salary()
    get_employees()
