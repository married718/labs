import tkinter as tk
import random

root = tk.Tk()
root.title("Предсказание")
root.geometry("400x200")

messages = [
    "Ты сегодня сделаешт что-то крутое!",
    "Сегодня - хороший день для чая",
    "Твоя следующая оценка - 5!"
]

label = tk.Label(root, text="Нажми на кнопку!", font=("Arial", 14))
label.pack(pady=20)

def show_prediction():
    text = random.choice(messages)
    label.config(text=text)

button = tk.Button(root, text="Скажи мне что-нибудь", command=show_prediction, font=("Arial", 12))
button.pack(pady=10)

root.mainloop() 