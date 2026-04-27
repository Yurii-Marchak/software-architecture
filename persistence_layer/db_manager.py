# persistence_layer/db_manager.py

from .database_factory import DatabaseFactory

# =====================================================================
# АЛЬТЕРНАТИВНИЙ (PYTHONIC) СПОСІБ РЕАЛІЗАЦІЇ СИНГЛТОНА (ДЕМОНСТРАЦІЯ)
# =====================================================================
# Оскільки в Python модулі імпортуються лише один раз, вони самі по собі 
# є синглтонами. Простіший спосіб реалізувати ту саму логіку - це використати 
# змінні на рівні модуля, замість створення класу з перевизначенням __new__:
#
# _active_connection = None
# _current_db_type = None
#
# def connect(db_type: str, config: dict):
#     global _active_connection, _current_db_type
#     
#     if _active_connection and _current_db_type == db_type:
#         return
#     if _active_connection:
#         _active_connection.disconnect()
#         
#     connector = DatabaseFactory.get_database_connector(db_type)
#     connector.connect(config)
#     _active_connection = connector
#     _current_db_type = db_type
#
# def get_connection():
#     if not _active_connection:
#         raise ConnectionError("Немає активного підключення до бази даних.")
#     return _active_connection
# =====================================================================


class DatabaseManager:
    """
    Класичний патерн Singleton для управління єдиним 
    активним підключенням до БД (залишено як основний метод).
    """
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(DatabaseManager, cls).__new__(cls, *args, **kwargs)
            cls._instance.connection = None
            cls._instance.current_db_type = None
        return cls._instance

    def connect(self, db_type: str, config: dict):
        if self.connection and self.current_db_type == db_type:
            return

        if self.connection:
            self.connection.disconnect()

        connector = DatabaseFactory.get_database_connector(db_type)
        connector.connect(config)
        
        self.connection = connector
        self.current_db_type = db_type

    def get_connection(self):
        if not self.connection:
            raise ConnectionError("Немає активного підключення до бази даних.")
        return self.connection

    def disconnect_all(self):
        if self.connection:
            self.connection.disconnect()
            self.connection = None
            self.current_db_type = None