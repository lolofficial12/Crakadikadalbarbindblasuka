import tkinter as tk
from tkinter import messagebox

class MatrixCalculator:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Matrix Calculator 🎲")
        self.root.geometry("350x500")
        
        # Загрузка стилей (темная тема)
        self.root.configure(bg="#1e1e1e")

        # --- Логика калькулятора ---
        self.buttons = []
        self.current_input = ""
        self.history = []

        # Создаем кнопки
        self.create_button = lambda text, col=1, row=1, size="50x50", color="black": lambda: self.create_button(text, col, row, size, color)
        
        # Сетка кнопок
        layout = [
            ("C", "C", "C", "C", "C"),
            ("C", "C", "C", "C", "C"),
            ("C", "C", "C", "C", "C"),
            ("=", "+", "-", "×", "÷"),
            ("=", "+", "-", "×", "÷"),
            ("=", "+", "-", "×", "÷"),
            ("=", "+", "-", "×", "÷"),
        ]

        for i, row in enumerate(layout):
            for j, btn_text in enumerate(row):
                self.create_button(btn_text)

        # --- Интерфейс ---
        self.create_label = lambda text="Matrix Calculator", size="30x30", bg="#2d2d2d": lambda: self.create_label(text, size, bg)

        # Функция создания кнопки
        def create_button(text, col, row, size="50x50", color="black"):
            btn = tk.Button(
                self.root,
                text=text,
                width=size,
                height=size,
                font=("Arial", 14, "bold"),
                bg=color,
                fg="white",
                activebackground="#4a4a4a",
                activeforeground="white",
                cursor="hand2",
                command=lambda: self.run_calculation()
            )
            btn.grid(row=row, column=col, padx=5, pady=5, sticky="e")

        # --- Отображение результата ---
        self.create_output = lambda text="", size="60x30", bg="#2d2d2d": lambda: self.create_output(text, size, bg)
        
        self.create_output(text="", size="60x30", bg="#2d2d2d")

        # --- Запуск ---
        self.create_label("Matrix Calculator", size="50x30", bg="#1e1e1e")
        self.create_output(text="", size="60x30", bg="#2d2d2d")
        
        self.root.mainloop()

    def create_label(self, text, size="50x30", bg="#2d2d2d"):
        label = tk.Label(self.root, text=text, font=("Arial", 16), bg=bg, fg="#00ff00")
        label.pack(side=tk.TOP, padx=5, pady=5)

    def create_output(self, text="", size="60x30", bg="#2d2d2d"):
        output = tk.Label(self.root, text=text, font=("Arial", 16), bg=bg, fg="#ff00ff")
        output.pack(side=tk.RIGHT, padx=5, pady=5)

    def run_calculation(self):
        # Очистка старого текста
        self.create_output(text="", size="60x30", bg="#2d2d2d")

        # Проверка на деление на ноль
        if self.current_input == "0":
            self.create_output(text="0", size="60x30", bg="#ff00ff")
            return

        if self.current_input == "C":
            self.current_input = ""
            self.history = []
            return

        # Добавляем в строку
        self.current_input += " " + self.current_input
        self.history.append(self.current_input)

        # Выполняем математический расчет
        if self.current_input == "=":
            self.calculate_result()
        else:
            self.calculate_result()

    def calculate_result(self):
        try:
            result = eval(self.current_input)
            # Округляем до 2 знаков
            result = round(result, 2)
            self.create_output(text=f"{result}", size="60x30", bg="#2d2d2d")
            
            # Визуальный эффект "Скопировано"
            self.create_output(text=f"Скопировано", size="60x30", bg="#2d2d2d")

        except:
            self.create_output(text="ОШИБКА", size="60x30", bg="#ff0000")

# --- Запуск приложения ---
if __name__ == "__main__":
    calculator = MatrixCalculator()
