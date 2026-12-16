import tkinter as tk
import random

root = tk.Tk()
root.title("Секретная кнопка")
root.geometry("300x350")

secret_index = random.randint(0, 3)

label = tk.Label(root, text="Найди секретную кнопку", font=("Arial", 12))
label.pack(pady=10)

def check_button(index):
    if index == secret_index:
        label.config(text="Поздравляем! Ты нашёл секрет!", fg="green")
    else:
        label.config(text="Попробуй ещё!", fg="red")

for i in range(4):
    btn = tk.Button(root, text=f"Кнопка {i+1}", font=("Arial", 12),
                    command=lambda i=i: check_button(i))
    btn.pack(pady=5)

root.mainloop()