# presentation_layer/main_window.py

import customtkinter as ctk
from tkinter import ttk

class MainWindow(ctk.CTk):
    def __init__(self, load_data_callback, show_charts_callback, create_dept_callback):
        super().__init__()
        self.title("Система управління співробітниками (Layered Architecture)")
        self.geometry("1000x650")
        
        self.load_data_callback = load_data_callback
        self.show_charts_callback = show_charts_callback
        self.create_dept_callback = create_dept_callback

        self._create_widgets()

    def _create_widgets(self):
        # --- ВЕРХНЯ ПАНЕЛЬ: Завантаження даних ---
        self.control_frame = ctk.CTkFrame(self)
        self.control_frame.pack(pady=10, padx=20, fill="x")

        self.db_label = ctk.CTkLabel(self.control_frame, text="Оберіть джерело даних:")
        self.db_label.pack(side="left", padx=10)

        self.db_combobox = ctk.CTkComboBox(self.control_frame, values=["MySQL", "MongoDB", "Excel"])
        self.db_combobox.pack(side="left", padx=10)

        self.load_btn = ctk.CTkButton(self.control_frame, text="Завантажити БД", command=self._on_load_clicked)
        self.load_btn.pack(side="left", padx=10)

        self.charts_btn = ctk.CTkButton(self.control_frame, text="Статистика та Графіки", command=self._on_charts_clicked)
        self.charts_btn.pack(side="right", padx=10)

        # --- СЕРЕДНЯ ПАНЕЛЬ: Створення нових відділів ---
        self.dept_frame = ctk.CTkFrame(self)
        self.dept_frame.pack(pady=5, padx=20, fill="x")

        self.dept_label = ctk.CTkLabel(self.dept_frame, text="Створити новий відділ:")
        self.dept_label.pack(side="left", padx=10)

        self.mod_type_combo = ctk.CTkComboBox(self.dept_frame, values=["Зміна зарплати (коеф.)", "Поле 'додатково'"])
        self.mod_type_combo.pack(side="left", padx=10)

        self.mod_value_entry = ctk.CTkEntry(self.dept_frame, placeholder_text="Введіть коеф. (напр. 0.85) або текст")
        self.mod_value_entry.pack(side="left", padx=10, fill="x", expand=True)

        self.create_dept_btn = ctk.CTkButton(self.dept_frame, text="Створити відділ", command=self._on_create_dept_clicked)
        self.create_dept_btn.pack(side="left", padx=10)
        self.create_dept_btn.configure(state="disabled") # Вимкнено до завантаження БД

        # --- НИЖНЯ ПАНЕЛЬ: Таблиця ---
        self.tree_frame = ctk.CTkFrame(self)
        self.tree_frame.pack(pady=10, padx=20, fill="both", expand=True)

        columns = ("id", "name", "role", "department", "salary", "additional")
        self.tree = ttk.Treeview(self.tree_frame, columns=columns, show="headings")
        
        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Ім'я")
        self.tree.heading("role", text="Роль (Тип)")
        self.tree.heading("department", text="Відділ")
        self.tree.heading("salary", text="Зарплата")
        self.tree.heading("additional", text="Додатково")
        
        self.tree.column("id", width=50, anchor="center")
        self.tree.column("salary", width=100, anchor="e")
        self.tree.column("additional", width=200, anchor="w")

        self.tree.pack(fill="both", expand=True)

    def _on_load_clicked(self):
        selected_db = self.db_combobox.get()
        self.load_data_callback(selected_db)

    def _on_charts_clicked(self):
        self.show_charts_callback()

    def _on_create_dept_clicked(self):
        mod_type_text = self.mod_type_combo.get()
        mod_value = self.mod_value_entry.get()
        self.create_dept_callback(mod_type_text, mod_value)

    def display_employees(self, employees_data):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        for emp in employees_data:
            self.tree.insert("", "end", values=(
                emp.get('id'), 
                emp.get('name'), 
                emp.get('role'), 
                emp.get('department'), 
                round(emp.get('salary', 0), 2),
                emp.get('additional')
            ))
        
        # Після успішного завантаження/оновлення активуємо кнопку створення відділу
        self.create_dept_btn.configure(state="normal")