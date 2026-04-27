# business_layer/department_service.py

class DepartmentService:
    @staticmethod
    def create_custom_department(base_employees: list, new_dept_number: int, mod_type: str, mod_value: str) -> list:
        """
        Створює один новий відділ на основі базового, використовуючи Prototype.
        Додає або модифікує унікальну властивість згідно з вибором користувача.
        """
        new_employees = []
        new_dept_name = f"Відділ {new_dept_number}"

        for emp in base_employees:
            # Клонуємо базового співробітника
            cloned_emp = emp.clone()
            
            # Оновлюємо базові поля
            cloned_emp.id = f"D{new_dept_number}-{emp.id}"
            cloned_emp.department = new_dept_name

            # Застосовуємо унікальну модифікацію
            if mod_type == "salary_modifier":
                multiplier = float(mod_value)
                # Перевіряємо, від якого поля залежить базова ЗП конкретної ролі
                if hasattr(cloned_emp, 'base_salary'):
                    cloned_emp.base_salary *= multiplier
                elif hasattr(cloned_emp, 'hourly_rate'):
                    cloned_emp.hourly_rate *= multiplier
            
            elif mod_type == "additional_field":
                # Динамічно додаємо новий атрибут об'єкту
                cloned_emp.additional_info = mod_value

            new_employees.append(cloned_emp)

        return new_employees