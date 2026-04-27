# database_layer/mysql_connector.py

import mysql.connector

class MySQLConnector:
    """
    Конектор для роботи з MySQL.
    """
    def __init__(self):
        self.connection = None

    def connect(self, config: dict):
        host = config.get('host', 'localhost')
        db_name = config.get('db_name', 'CompanyDB')
        username = config.get('username', 'root')
        password = config.get('password', '')
        
        try:
            self.connection = mysql.connector.connect(
                host=host,
                database=db_name,
                user=username,
                password=password
            )
            print("Успішне підключення до MySQL.")
        except mysql.connector.Error as err:
            print(f"Помилка підключення до MySQL: {err}")
            self.connection = None

    def fetch_all(self) -> list:
        if not self.connection or not self.connection.is_connected():
            raise ConnectionError("Немає підключення до MySQL.")
        
        # Завдяки dictionary=True драйвер одразу повертає дані у вигляді словників
        cursor = self.connection.cursor(dictionary=True)
        query = "SELECT * FROM Employees"
        
        try:
            cursor.execute(query)
            results = cursor.fetchall()
            
            cleaned_results = []
            for row in results:
                # Очищаємо від значень None
                cleaned_dict = {k: v for k, v in row.items() if v is not None}
                cleaned_results.append(cleaned_dict)
                
            cursor.close()
            return cleaned_results
        except mysql.connector.Error as err:
            print(f"Помилка виконання запиту до MySQL: {err}")
            return []

    def disconnect(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()
            self.connection = None
            print("Відключено від MySQL.")