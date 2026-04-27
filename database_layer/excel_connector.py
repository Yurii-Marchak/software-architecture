# database_layer/excel_connector.py

import pandas as pd
import math

class ExcelConnector:
    """
    Конектор для читання даних з файлів Excel (емуляція бази даних).
    """
    def __init__(self):
        self.file_path = None

    def connect(self, config: dict):
        """Імітує підключення, зберігаючи шлях до файлу."""
        self.file_path = config.get('file_path', 'data/employees_data.xlsx')
        print(f"Готово до читання файлу: {self.file_path}")

    def fetch_all(self) -> list:
        """Читає Excel файл та конвертує рядки у список словників."""
        if not self.file_path:
            raise ConnectionError("Не вказано шлях до файлу Excel.")
        
        try:
            # Читаємо Excel за допомогою pandas
            df = pd.read_excel(self.file_path)
            
            # Pandas перетворює порожні клітинки на NaN.
            # Замінюємо NaN на None, щоб код на рівні Repository працював коректно.
            df = df.where(pd.notnull(df), None)
            
            # Конвертуємо DataFrame у список словників
            records = df.to_dict(orient='records')
            
            # Додаткова очистка: видаляємо ключі зі значенням None
            cleaned_records = []
            for record in records:
                clean_rec = {k: v for k, v in record.items() if v is not None}
                cleaned_records.append(clean_rec)
                
            return cleaned_records
        except FileNotFoundError:
            print(f"Файл {self.file_path} не знайдено.")
            return []
        except Exception as e:
            print(f"Помилка читання Excel: {e}")
            return []

    def disconnect(self):
        """Скидає шлях до файлу."""
        self.file_path = None
        print("Відключено від Excel джерела.")