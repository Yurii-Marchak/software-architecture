# presentation_layer/charts_view.py

import customtkinter as ctk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class ChartsWindow(ctk.CTkToplevel):
    def __init__(self, master, dept_counts, avg_salaries):
        """
        Вікно для відображення статистики.
        :param master: головне вікно (батьківське)
        :param dept_counts: словник виду {'Відділ 1': 10, 'Відділ 2': 15}
        :param avg_salaries: словник виду {'Відділ 1': 1500.50, 'Відділ 2': 1800.00}
        """
        super().__init__(master)
        self.title("Аналітика по відділах")
        self.geometry("900x500")
        
        # Робимо вікно модальним (блокує головне вікно, поки відкрите це)
        self.grab_set()

        self.dept_counts = dept_counts
        self.avg_salaries = avg_salaries

        self._create_charts()

    def _create_charts(self):
        # Створюємо фігуру matplotlib з двома підграфіками (1 рядок, 2 колонки)
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.5))
        fig.patch.set_facecolor('#ebebeb') # Світлий фон під стиль вікна

        # === Графік 1: Кількість співробітників ===
        departments_c = list(self.dept_counts.keys())
        counts = list(self.dept_counts.values())
        
        ax1.bar(departments_c, counts, color='royalblue')
        ax1.set_title("Кількість співробітників у відділах")
        ax1.set_ylabel("Кількість осіб")
        ax1.tick_params(axis='x', rotation=15)

        # === Графік 2: Середня зарплата ===
        departments_s = list(self.avg_salaries.keys())
        salaries = list(self.avg_salaries.values())
        
        ax2.bar(departments_s, salaries, color='seagreen')
        ax2.set_title("Середня зарплата по відділах")
        ax2.set_ylabel("Грошові одиниці")
        ax2.tick_params(axis='x', rotation=15)

        fig.tight_layout()

        # Вбудовуємо фігуру matplotlib у вікно CustomTkinter
        canvas = FigureCanvasTkAgg(fig, master=self)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)