# persistence_layer/database_factory.py

from database_layer.mongodb_connector import MongoDBConnector
from database_layer.mysql_connector import MySQLConnector
from database_layer.excel_connector import ExcelConnector

class DatabaseFactory:
    @staticmethod
    def get_database_connector(db_type: str):
        if db_type == "MongoDB":
            return MongoDBConnector()
        elif db_type == "MySQL":
            return MySQLConnector()
        elif db_type == "Excel":
            return ExcelConnector()
        else:
            raise ValueError(f"Непідтримуваний тип бази даних: {db_type}")