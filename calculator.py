import tkinter as tk
from tkinter import messagebox
import math

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Мой Крутой Калькулятор")
        self.root.resizable(False, False)

        self.expression = ""  # строка выражения для отображения

        # Поле ввода (только для чтения — ввод идёт через кнопки/клавиатуру)
        self.display = tk.Entry(
            root, width=25, font=("Arial", 20),
            justify="right", state="readonly", bd=8
        )
        self.display.grid(row=0, column=0, columnspan=4, padx=5, pady=5)

        # Кнопки
        buttons = [
            ("C", 1, 0), ("^(0,5)", 1, 1), ("Back", 1, 2), ("=", 1, 3),
            ("7", 2, 0), ("8", 2, 1), ("9", 2, 2), ("+", 2, 3),
            ("4", 3, 0), ("5", 3, 1), ("6", 3, 2), ("-", 3, 3),
            ("1", 4, 0), ("2", 4, 1), ("3", 4, 2), ("*", 4, 3),
            ("0", 5, 0), (".", 5, 1), (",", 5, 2), ("/", 5, 3),
        ]

        for text, row, col in buttons:
            if text == "=":
                btn = tk.Button(root, text=text, font=("Arial", 16),
                                command=self.calculate, bg="#a0d0a0")
            elif text == "C":
                btn = tk.Button(root, text=text, font=("Arial", 16),
                                command=self.clear, bg="#d0a0a0")
            elif text == "Back":
                btn = tk.Button(root, text=text, font=("Arial", 16),
                                command=self.backspace, bg="#d0d0a0")
            elif text == "^(0,5)":
                btn = tk.Button(root, text=text, font=("Arial", 16),
                                command=self.sqrt, bg="#a0a0c0")
            else:
                btn = tk.Button(root, text=text, font=("Arial", 16),
                                command=lambda t=text: self.append(t))
            btn.grid(row=row, column=col, padx=3, pady=3, sticky="nsew")

        # Растягиваем колонки/строки
        for i in range(4):
            root.grid_columnconfigure(i, weight=1)
        for i in range(1, 6):
            root.grid_rowconfigure(i, weight=1)

        # Привязка клавиатуры
        root.bind("<Key>", self.key_press)
        root.focus_set()

    # ---------- Вспомогательные ----------
    def update_display(self):
        self.display.config(state="normal")
        self.display.delete(0, tk.END)
        self.display.insert(0, self.expression)
        self.display.config(state="readonly")

    def append(self, char):
        # Заменяем запятую на точку
        if char == ",":
            char = "."
        # Запрет двух точек подряд / нескольких операторов подряд
        if char == "." and "." in self.expression.split("+")[-1].split("-")[-1].split("*")[-1].split("/")[-1]:
            return
        self.expression += char
        self.update_display()

    def clear(self):
        self.expression = ""
        self.update_display()

    def backspace(self):
        self.expression = self.expression[:-1]
        self.update_display()

    # ---------- Операции ----------
    def sqrt(self):
        try:
            value = float(self.expression)
            if value < 0:
                messagebox.showerror("Ошибка", "Нельзя извлечь корень из отрицательного числа")
                return
            self.expression = str(math.sqrt(value))
        except ValueError:
            messagebox.showerror("Ошибка", "Некорректное число")
            self.expression = ""
        self.update_display()

    def calculate(self):
        try:
            expr = self.expression.replace(",", ".")
            # Защита от деления на ноль
            if "/0" in expr.replace(" ", ""):
                messagebox.showerror("Ошибка", "Деление на ноль!")
                self.expression = ""
                self.update_display()
                return
            result = eval(expr, {"__builtins__": None}, {})
            self.expression = str(result)
        except ZeroDivisionError:
            messagebox.showerror("Ошибка", "Деление на ноль!")
            self.expression = ""
        except Exception:
            messagebox.showerror("Ошибка", "Некорректное выражение")
            self.expression = ""
        self.update_display()

    # ---------- Клавиатура ----------
    def key_press(self, event):
        key = event.char
        if key in "0123456789+-*/().":
            self.append(key)
        elif key == ",":
            self.append(".")
        elif key == "\r" or key == "=":   # Enter
            self.calculate()
        elif key == "\x08":               # Backspace
            self.backspace()
        elif key.lower() == "c":
            self.clear()
        elif key == "r":                  # R — корень
            self.sqrt()


if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()
