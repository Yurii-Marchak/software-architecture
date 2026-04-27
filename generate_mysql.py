# generate_mysql.py

import mysql.connector

SERVER = 'localhost'
USERNAME = 'root'
PASSWORD = 'marchak1234.'
DATABASE = 'CompanyDB'

employees_data = [
    ('S001', 'Василь Лисенко', 'Manager', 'Відділ 1', 26000.0, 5500.0, None, None, None, None, None, None),
    ('S002', 'Ірина Бондар', 'OfficeClerk', 'Відділ 1', None, None, 155.0, 165, None, None, None, None),
    ('S003', 'Максим Павленко', 'SalesManager', 'Відділ 1', 16000.0, None, None, None, 0.06, 210000.0, None, None),
    ('S004', 'Юлія Кравченко', 'SysAdmin', 'Відділ 1', 31000.0, None, None, None, None, None, 25, 320.0)
]

def create_mysql_db():
    try:
        # Підключаємось спочатку до сервера, щоб створити БД (якщо її немає)
        conn = mysql.connector.connect(
            host=SERVER,
            user=USERNAME,
            password=PASSWORD
        )
        cursor = conn.cursor()

        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DATABASE}")
        cursor.execute(f"USE {DATABASE}")

        # Видаляємо таблицю, якщо вона вже існує, щоб уникнути помилок при повторному запуску
        cursor.execute("DROP TABLE IF EXISTS Employees")

        cursor.execute("""
        CREATE TABLE Employees (
            id VARCHAR(50) PRIMARY KEY,
            name VARCHAR(100),
            role VARCHAR(50),
            department VARCHAR(50),
            base_salary FLOAT NULL,
            bonus FLOAT NULL,
            hourly_rate FLOAT NULL,
            hours_per_month INT NULL,
            commission_rate FLOAT NULL,
            monthly_sales FLOAT NULL,
            on_call_hours INT NULL,
            on_call_rate FLOAT NULL
        )
        """)
        print("Таблицю Employees успішно створено.")

        # MySQL використовує %s замість ? для параметризації
        insert_query = """
        INSERT INTO Employees (id, name, role, department, base_salary, bonus, 
                               hourly_rate, hours_per_month, commission_rate, 
                               monthly_sales, on_call_hours, on_call_rate)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        cursor.executemany(insert_query, employees_data)
        conn.commit() # Підтверджуємо зміни
        
        print(f"Успішно додано {cursor.rowcount} записів до MySQL.")

        cursor.close()
        conn.close()

    except mysql.connector.Error as err:
        print(f"Помилка роботи з MySQL: {err}")

if __name__ == "__main__":
    create_mysql_db()