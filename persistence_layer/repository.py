# persistence_layer/repository.py

from .db_manager import DatabaseManager
from business_layer.models import Manager, OfficeClerk, SalesManager, SysAdmin

class EmployeeRepository:
    """
    Repository відповідає за отримання сирих даних з поточного підключення
    та їх мапінг (перетворення) у бізнес-моделі (об'єкти).
    """
    def __init__(self):
        self.db_manager = DatabaseManager()

    def get_all_employees(self) -> list:
        # Отримуємо активний конектор (MongoDB, SQL або Excel)
        connector = self.db_manager.get_connection()
        
        # Викликаємо метод отримання "сирих" даних (у вигляді списку словників)
        raw_data = connector.fetch_all()
        
        employees = []
        for row in raw_data:
            role = row.get("role")
            
            try:
                if role == "Manager":
                    emp = Manager(row['id'], row['name'], row['department'], 
                                  row['base_salary'], row['bonus'])
                elif role == "OfficeClerk":
                    emp = OfficeClerk(row['id'], row['name'], row['department'], 
                                      row['hourly_rate'], row['hours_per_month'])
                elif role == "SalesManager":
                    emp = SalesManager(row['id'], row['name'], row['department'], 
                                       row['base_salary'], row['commission_rate'], row['monthly_sales'])
                elif role == "SysAdmin":
                    emp = SysAdmin(row['id'], row['name'], row['department'], 
                                   row['base_salary'], row['on_call_hours'], row['on_call_rate'])
                else:
                    continue # Пропускаємо невідомі ролі
                
                employees.append(emp)
            except KeyError as e:
                # Обробка помилок, якщо в БД бракує якогось поля
                print(f"Помилка мапінгу співробітника {row.get('name')}: відсутнє поле {e}")
                
        return employees