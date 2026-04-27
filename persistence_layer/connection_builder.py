# persistence_layer/connection_builder.py

class ConnectionConfigBuilder:
    """
    Патерн Builder для покрокового створення конфігурації підключення до БД.
    """
    def __init__(self):
        self._config = {}

    def set_host(self, host: str):
        self._config['host'] = host
        return self

    def set_port(self, port: int):
        self._config['port'] = port
        return self

    def set_username(self, username: str):
        self._config['username'] = username
        return self

    def set_password(self, password: str):
        self._config['password'] = password
        return self

    def set_database_name(self, db_name: str):
        self._config['db_name'] = db_name
        return self

    def set_file_path(self, file_path: str):
        """Специфічний метод для роботи з Excel файлами"""
        self._config['file_path'] = file_path
        return self

    def build(self) -> dict:
        """Повертає готовий словник з налаштуваннями"""
        return self._config