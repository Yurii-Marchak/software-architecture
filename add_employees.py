# add_employees.py

import mysql.connector
import pymongo
import pandas as pd

# 1. Дані для MySQL
mysql_data = [
    ('S005', 'Максим Дорошенко', 'Manager', 'Відділ 1', 28000.0, 5000.0, None, None, None, None, None, None),
    ('S006', 'Аліна Костюк', 'Manager', 'Відділ 1', 29000.0, 4000.0, None, None, None, None, None, None),
    ('S007', 'Євген Карпенко', 'OfficeClerk', 'Відділ 1', None, None, 160.0, 160, None, None, None, None),
    ('S008', 'Вікторія Смаль', 'OfficeClerk', 'Відділ 1', None, None, 150.0, 155, None, None, None, None),
    ('S009', 'Роман Гаврилюк', 'SalesManager', 'Відділ 1', 15000.0, None, None, None, 0.05, 250000.0, None, None),
    ('S010', 'Софія Литвин', 'SalesManager', 'Відділ 1', 17000.0, None, None, None, 0.07, 180000.0, None, None),
    ('S011', 'Артем Дзюба', 'SysAdmin', 'Відділ 1', 32000.0, None, None, None, None, None, 20, 300.0),
    ('S012', 'Дарина Власенко', 'SysAdmin', 'Відділ 1', 30500.0, None, None, None, None, None, 15, 350.0)
]

try:
    conn = mysql.connector.connect(host='localhost', user='root', password='marchak1234.', database='CompanyDB')
    cursor = conn.cursor()
    cursor.executemany("""
        INSERT INTO Employees (id, name, role, department, base_salary, bonus, hourly_rate, 
                               hours_per_month, commission_rate, monthly_sales, on_call_hours, on_call_rate) 
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, mysql_data)
    conn.commit()
    print("✅ MySQL: Успішно додано 8 нових робітників.")
except Exception as e: 
    print(f"❌ Помилка MySQL: {e}")

# 2. Дані для MongoDB
mongo_data = [
    {"id": "M005", "name": "Максим Дорошенко", "role": "Manager", "department": "Відділ 1", "base_salary": 28000, "bonus": 5000},
    {"id": "M006", "name": "Аліна Костюк", "role": "Manager", "department": "Відділ 1", "base_salary": 29000, "bonus": 4000},
    {"id": "M007", "name": "Євген Карпенко", "role": "OfficeClerk", "department": "Відділ 1", "hourly_rate": 160, "hours_per_month": 160},
    {"id": "M008", "name": "Вікторія Смаль", "role": "OfficeClerk", "department": "Відділ 1", "hourly_rate": 150, "hours_per_month": 155},
    {"id": "M009", "name": "Роман Гаврилюк", "role": "SalesManager", "department": "Відділ 1", "base_salary": 15000, "commission_rate": 0.05, "monthly_sales": 250000},
    {"id": "M010", "name": "Софія Литвин", "role": "SalesManager", "department": "Відділ 1", "base_salary": 17000, "commission_rate": 0.07, "monthly_sales": 180000},
    {"id": "M011", "name": "Артем Дзюба", "role": "SysAdmin", "department": "Відділ 1", "base_salary": 32000, "on_call_hours": 20, "on_call_rate": 300},
    {"id": "M012", "name": "Дарина Власенко", "role": "SysAdmin", "department": "Відділ 1", "base_salary": 30500, "on_call_hours": 15, "on_call_rate": 350}
]

try:
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    client["company_db"]["employees"].insert_many(mongo_data)
    print("✅ MongoDB: Успішно додано 8 нових робітників.")
except Exception as e: 
    print(f"❌ Помилка MongoDB: {e}")

# 3. Дані для Excel
excel_data = [
    {"id": "E005", "name": "Максим Дорошенко", "role": "Manager", "department": "Відділ 1", "base_salary": 28000, "bonus": 5000},
    {"id": "E006", "name": "Аліна Костюк", "role": "Manager", "department": "Відділ 1", "base_salary": 29000, "bonus": 4000},
    {"id": "E007", "name": "Євген Карпенко", "role": "OfficeClerk", "department": "Відділ 1", "hourly_rate": 160, "hours_per_month": 160},
    {"id": "E008", "name": "Вікторія Смаль", "role": "OfficeClerk", "department": "Відділ 1", "hourly_rate": 150, "hours_per_month": 155},
    {"id": "E009", "name": "Роман Гаврилюк", "role": "SalesManager", "department": "Відділ 1", "base_salary": 15000, "commission_rate": 0.05, "monthly_sales": 250000},
    {"id": "E010", "name": "Софія Литвин", "role": "SalesManager", "department": "Відділ 1", "base_salary": 17000, "commission_rate": 0.07, "monthly_sales": 180000},
    {"id": "E011", "name": "Артем Дзюба", "role": "SysAdmin", "department": "Відділ 1", "base_salary": 32000, "on_call_hours": 20, "on_call_rate": 300},
    {"id": "E012", "name": "Дарина Власенко", "role": "SysAdmin", "department": "Відділ 1", "base_salary": 30500, "on_call_hours": 15, "on_call_rate": 350}
]

try:
    file_path = 'data/employees_data.xlsx'
    df_old = pd.read_excel(file_path)
    df_new = pd.DataFrame(excel_data)
    df_combined = pd.concat([df_old, df_new], ignore_index=True)
    df_combined.to_excel(file_path, index=False)
    print("✅ Excel: Успішно додано 8 нових робітників.")
except Exception as e: 
    print(f"❌ Помилка Excel: {e}")