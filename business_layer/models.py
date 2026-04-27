# business_layer/models.py

import copy
from abc import ABC, abstractmethod

class Employee(ABC):
    """
    Базовий абстрактний клас для всіх співробітників.
    Реалізує патерн Prototype через метод clone().
    """
    def __init__(self, emp_id, name, department):
        self.id = emp_id
        self.name = name
        self.department = department

    @abstractmethod
    def compensation(self) -> float:
        """Абстрактний метод для розрахунку зарплати"""
        pass

    def clone(self):
        """Паттерн Prototype: створення точної копії об'єкта."""
        return copy.deepcopy(self)

    def to_dict(self):
        """Допоміжний метод для зручного відображення на рівні Presentation"""
        return {
            "id": self.id,
            "name": self.name,
            "role": self.__class__.__name__,
            "department": self.department,
            "salary": self.compensation(),
            # Динамічно отримуємо поле 'additional_info', якщо воно було додане
            "additional": getattr(self, 'additional_info', "")
        }

class Manager(Employee):
    def __init__(self, emp_id, name, department, base_salary, bonus):
        super().__init__(emp_id, name, department)
        self.base_salary = base_salary
        self.bonus = bonus

    def compensation(self) -> float:
        return self.base_salary + self.bonus

class OfficeClerk(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_per_month):
        super().__init__(emp_id, name, department)
        self.hourly_rate = hourly_rate
        self.hours_per_month = hours_per_month

    def compensation(self) -> float:
        return self.hourly_rate * self.hours_per_month

class SalesManager(Employee):
    def __init__(self, emp_id, name, department, base_salary, commission_rate, monthly_sales):
        super().__init__(emp_id, name, department)
        self.base_salary = base_salary
        self.commission_rate = commission_rate
        self.monthly_sales = monthly_sales

    def compensation(self) -> float:
        return self.base_salary + (self.commission_rate * self.monthly_sales)

class SysAdmin(Employee):
    def __init__(self, emp_id, name, department, base_salary, on_call_hours, on_call_rate):
        super().__init__(emp_id, name, department)
        self.base_salary = base_salary
        self.on_call_hours = on_call_hours
        self.on_call_rate = on_call_rate

    def compensation(self) -> float:
        return self.base_salary + (self.on_call_hours * self.on_call_rate)