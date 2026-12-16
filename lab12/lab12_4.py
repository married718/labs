import tkinter as tk

root = tk.Tk()
root.title("Терпение")
root.geometry("400x200")

clicks = 0

label = tk.Label(root, text="", font=("Arial", 12, "bold"), fg="purple")
label.pack(pady=20)

def on_click():
    global clicks
    clicks += 1
    if clicks == 7:
        label.config(text="Ты настойчив! Вот тебе сюрприз: ты победил!")

btn = tk.Button(root, text="Запустить", command=on_click, font=("Arial", 12))
btn.pack(pady=10)

root.mainloop()