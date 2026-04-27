# main.py

import customtkinter as ctk
from tkinter import messagebox

from presentation_layer.main_window import MainWindow
from presentation_layer.charts_view import ChartsWindow

from business_layer.department_service import DepartmentService
from business_layer.statistics_service import StatisticsService

from persistence_layer.db_manager import DatabaseManager
from persistence_layer.repository import EmployeeRepository
from persistence_layer.connection_builder import ConnectionConfigBuilder

class AppController:
    def __init__(self):
        self.base_employees = [] # Сирі дані з Відділу 1
        self.all_employees = []  # Загальний список для таблиці та графіків
        self.current_dept_count = 1 # Лічильник згенерованих відділів
        
        self.main_window = MainWindow(
            load_data_callback=self.load_data,
            show_charts_callback=self.show_charts,
            create_dept_callback=self.create_custom_dept
        )
        
    def load_data(self, db_type):
        if not db_type:
            messagebox.showwarning("Увага", "Оберіть джерело даних!")
            return
        
        builder = ConnectionConfigBuilder()
        
        if db_type == "MongoDB":
            config = builder.set_host("localhost").set_port(27017).set_database_name("company_db").build()
        elif db_type == "MySQL":
            config = builder.set_host("localhost").set_database_name("CompanyDB").set_username("root").set_password("marchak1234.").build()
        elif db_type == "Excel":
            config = builder.set_file_path("data/employees_data.xlsx").build()
        else:
            return
        
        try:
            db_manager = DatabaseManager()
            db_manager.connect(db_type, config)
            
            repo = EmployeeRepository()
            self.base_employees = repo.get_all_employees()
            
            if not self.base_employees:
                messagebox.showinfo("Інформація", "Дані не знайдені у базі.")
                return
            
            # Скидаємо стан до 1 відділу при завантаженні нової БД
            self.all_employees = list(self.base_employees)
            self.current_dept_count = 1
            
            self._update_ui()
            messagebox.showinfo("Успіх", "Дані успішно завантажено! Тепер ви можете створювати нові відділи.")
            
        except Exception as e:
            messagebox.showerror("Помилка", f"Сталася помилка:\n{e}")

    def create_custom_dept(self, combo_choice, mod_value):
        if not self.base_employees:
            messagebox.showwarning("Увага", "Спочатку завантажте дані!")
            return
        if not mod_value.strip():
            messagebox.showwarning("Увага", "Введіть значення у поле!")
            return

        # Визначаємо тип модифікації на основі вибраного в інтерфейсі
        mod_type = "salary_modifier" if "зарплати" in combo_choice else "additional_field"

        if mod_type == "salary_modifier":
            try:
                float(mod_value)
            except ValueError:
                messagebox.showerror("Помилка", "Для зміни зарплати введіть число (наприклад, 0.85).")
                return

        # Збільшуємо номер відділу та генеруємо співробітників
        self.current_dept_count += 1
        new_dept = DepartmentService.create_custom_department(
            self.base_employees, 
            self.current_dept_count, 
            mod_type, 
            mod_value
        )
        
        self.all_employees.extend(new_dept)
        self._update_ui()
        self.main_window.mod_value_entry.delete(0, "end") # Очищаємо поле вводу
        
    def _update_ui(self):
        employees_dicts = [emp.to_dict() for emp in self.all_employees]
        self.main_window.display_employees(employees_dicts)

    def show_charts(self):
        if not self.all_employees:
            messagebox.showwarning("Увага", "Немає даних для побудови графіків!")
            return
        
        dept_counts, avg_salaries = StatisticsService.calculate_statistics(self.all_employees)
        ChartsWindow(self.main_window, dept_counts, avg_salaries)
        
    def run(self):
        self.main_window.mainloop()

if __name__ == "__main__":
    ctk.set_appearance_mode("System")
    ctk.set_default_color_theme("blue") 
    app = AppController()
    app.run()