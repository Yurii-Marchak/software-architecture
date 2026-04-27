layered_architecture_app/
│
├── presentation_layer/           # Рівень представлення (GUI)
│   ├── __init__.py
│   ├── main_window.py            # Головне вікно програми (кнопки, вибір БД)
│   └── charts_view.py            # Відображення графіків (наприклад, через matplotlib)
│
├── business_layer/               # Рівень логіки (Бізнес-логіка та Моделі)
│   ├── __init__.py
│   ├── models.py                 # Класи Manager, OfficeClerk, SalesManager, SysAdmin
│   ├── statistics_service.py     # Логіка підрахунку середньої ЗП, групування даних
│   └── department_service.py     # Логіка створення нових відділів (використання Prototype)
│
├── persistence_layer/            # Рівень даних (Паттерни та абстракції доступу)
│   ├── __init__.py
│   ├── database_factory.py       # Factory Method для створення підключень
│   ├── connection_builder.py     # Builder для конструювання рядків підключення
│   ├── db_manager.py             # Singleton для управління єдиним екземпляром підключення
│   └── repository.py             # Абстракція для отримання даних співробітників
│
├── database_layer/               # База даних (Драйвери та конкретні реалізації)
│   ├── __init__.py
│   ├── mongodb_connector.py      # Реалізація підключення до MongoDB
│   ├── sqlserver_connector.py    # Реалізація підключення до SQL Server
│   └── excel_connector.py        # Реалізація читання з Excel
│
├── data/                         # Папка для локальних файлів
│   └── employees_data.xlsx       # Файл Excel (як одна з баз даних)
│
├── main.py                       # Точка входу в програму (запуск GUI)
└── requirements.txt              # Список залежностей проекту