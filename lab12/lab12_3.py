import tkinter as tk
import random

root = tk.Tk()
root.title("Угадай число")
root.geometry("350x250")

secret = random.randint(1, 100)
attempts = 0

tk.Label(root, text="Я загадал число от 1 до 100", font=("Arial", 12)).pack(pady=10)

entry = tk.Entry(root, font=("Arial", 12))
entry.pack(pady=5)

result_label = tk.Label(root, text="", font=("Arial", 12, "bold"))
result_label.pack(pady=10)

attempts_label = tk.Label(root, text="Попыток: 0")
attempts_label.pack()

def check_guess():
    global attempts
    try:
        guess = int(entry.get())
    except ValueError:
        result_label.config(text="Введите число!", fg="red")
        return
    
    attempts += 1
    attempts_label.config(text=f"Попыток: {attempts}")

    if guess == secret:
        result_label.config(text="Ты угадал!", fg="green")
    elif guess < secret:
        result_label.config(text="Больше!", fg="blue")
    else:
        result_label.config(text="Меньше!", fg="blue")

btn = tk.Button(root, text="Угадать", command=check_guess, font=("Arial", 12))
btn.pack(pady=10)

root.mainloop()