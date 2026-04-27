# generate_excel.py

import pandas as pd
import os

# Тестові дані (список словників)
employees_data = [
    {"id": "E001", "name": "Олександр Іваненко", "role": "Manager", "department": "Відділ 1", "base_salary": 25000, "bonus": 5000},
    {"id": "E002", "name": "Марія Петренко", "role": "OfficeClerk", "department": "Відділ 1", "hourly_rate": 150, "hours_per_month": 160},
    {"id": "E003", "name": "Іван Сидоренко", "role": "SalesManager", "department": "Відділ 1", "base_salary": 15000, "commission_rate": 0.05, "monthly_sales": 200000},
    {"id": "E004", "name": "Анна Коваленко", "role": "SysAdmin", "department": "Відділ 1", "base_salary": 30000, "on_call_hours": 20, "on_call_rate": 300}
]

def create_excel_db():
    # Створюємо папку data, якщо вона не існує
    os.makedirs('data', exist_ok=True)
    
    # Конвертуємо список словників у DataFrame
    df = pd.DataFrame(employees_data)
    
    # Зберігаємо у файл Excel
    file_path = 'data/employees_data.xlsx'
    df.to_excel(file_path, index=False)
    print(f"Файл успішно створено: {file_path}")

if __name__ == "__main__":
    create_excel_db()