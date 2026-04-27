# database_layer/mongodb_connector.py

import pymongo

class MongoDBConnector:
    """
    Конектор для роботи з MongoDB.
    """
    def __init__(self):
        self.client = None
        self.db = None

    def connect(self, config: dict):
        """Встановлює підключення до MongoDB на основі конфігурації."""
        host = config.get('host', 'localhost')
        port = config.get('port', 27017)
        db_name = config.get('db_name', 'company_db')
        
        try:
            # Формуємо рядок підключення. Для простоти тут без авторизації, 
            # але в реальному проекті додаються username та password
            connection_string = f"mongodb://{host}:{port}/"
            self.client = pymongo.MongoClient(connection_string, serverSelectionTimeoutMS=5000)
            self.db = self.client[db_name]
            
            # Перевірка з'єднання
            self.client.server_info() 
            print("Успішне підключення до MongoDB.")
        except Exception as e:
            print(f"Помилка підключення до MongoDB: {e}")
            self.client = None

    def fetch_all(self) -> list:
        """Отримує всі записи з колекції employees."""
        # Змінено перевірку на явне порівняння з None
        if self.db is None:
            raise ConnectionError("Немає підключення до MongoDB.")
        
        # Витягуємо дані з колекції 'employees', відкидаючи внутрішній '_id' MongoDB
        collection = self.db['employees']
        data = list(collection.find({}, {'_id': 0}))
        return data
        
    def disconnect(self):
        """Закриває підключення."""
        # Безпечна перевірка для клієнта
        if self.client is not None:
            self.client.close()
            self.client = None
            self.db = None
            print("Відключено від MongoDB.")