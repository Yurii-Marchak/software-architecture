# generate_mongodb.py

import pymongo

employees_data = [
    {"id": "M001", "name": "Дмитро Козак", "role": "Manager", "department": "Відділ 1", "base_salary": 27000, "bonus": 4500},
    {"id": "M002", "name": "Олена Ткач", "role": "OfficeClerk", "department": "Відділ 1", "hourly_rate": 160, "hours_per_month": 150},
    {"id": "M003", "name": "Тарас Шевчук", "role": "SalesManager", "department": "Відділ 1", "base_salary": 14000, "commission_rate": 0.07, "monthly_sales": 180000},
    {"id": "M004", "name": "Віктор Мороз", "role": "SysAdmin", "department": "Відділ 1", "base_salary": 32000, "on_call_hours": 15, "on_call_rate": 350}
]

def create_mongo_db():
    try:
        # Підключаємось до локального сервера MongoDB
        client = pymongo.MongoClient("mongodb://localhost:27017/")
        
        # Обираємо базу даних (створиться автоматично при записі)
        db = client["company_db"]
        collection = db["employees"]
        
        # Очищаємо колекцію перед вставкою (щоб уникнути дублікатів при повторному запуску)
        collection.drop()
        
        # Вставляємо дані
        collection.insert_many(employees_data)
        
        print(f"Успішно додано {len(employees_data)} записів до MongoDB (база: company_db, колекція: employees).")
    except Exception as e:
        print(f"Помилка підключення або запису до MongoDB: {e}")

if __name__ == "__main__":
    create_mongo_db()