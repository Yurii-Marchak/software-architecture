# business_layer/statistics_service.py

class StatisticsService:
    @staticmethod
    def calculate_statistics(employees: list):
        """
        Проводить статистичний аналіз по співробітниках з різних відділів.
        
        :param employees: список усіх об'єктів Employee
        :return: (dept_counts, avg_salaries) - два словники для побудови графіків
        """
        dept_counts = {}
        dept_total_salary = {}

        # Збір сирих даних
        for emp in employees:
            dept = emp.department
            salary = emp.compensation()

            # Підрахунок кількості
            dept_counts[dept] = dept_counts.get(dept, 0) + 1
            
            # Сумування зарплат
            dept_total_salary[dept] = dept_total_salary.get(dept, 0.0) + salary

        # Обчислення середньої зарплати
        avg_salaries = {}
        for dept in dept_counts:
            avg_salaries[dept] = round(dept_total_salary[dept] / dept_counts[dept], 2)

        return dept_counts, avg_salaries