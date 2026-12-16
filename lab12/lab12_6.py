import tkinter as tk

root = tk.Tk()
root.title("Конвертер валют")
root.geometry("450x300")
root.configure(bg="#f0f0f0")

rates = {
    "USD": 0.012,
    "EUR": 0.0111,
    "GBP": 0.0092,
    "JPY": 1.93
}

tk.Label(root, text="Введите сумму в рублях:", bg="#f0f0f0", font=("Arial", 12)).grid(row=0, column=0, columnspan=2, pady=10)

entry_rub = tk.Entry(root, font=("Arial", 14), justify="center")
entry_rub.grid(row=1, column=0, columnspan=2, pady=5, padx=20, sticky="ew")

result_label = tk.Label(root, text="Результат появится здесь", bg="#f0f0f0", font=("Arial", 12, "italic"))
result_label.grid(row=2, column=0, columnspan=2, pady=15)

def convert(currency):
    try:
        rub_amount = float(entry_rub.get())
    except ValueError:
        result_label.config(text="Ошибка: введите число!", fg="red")
        return

    converted = rub_amount * rates[currency]
    result_label.config(text=f"{rub_amount:.2f} RUB = {converted:.2f} {currency}", fg="navy")

btn_usd = tk.Button(root, text="USD ($)", bg="#85bb65", fg="white", font=("Arial", 10, "bold"), command=lambda: convert("USD"))
btn_usd.grid(row=3, column=0, padx=5, pady=5, sticky="ew")

btn_eur = tk.Button(root, text="EUR (€)", bg="#003399", fg="white", font=("Arial", 10, "bold"), command=lambda: convert("EUR"))
btn_eur.grid(row=3, column=1, padx=5, pady=5, sticky="ew")

btn_gbp = tk.Button(root, text="GBP (£)", bg="#CF142B", fg="white", font=("Arial", 10, "bold"), command=lambda: convert("GBP"))
btn_gbp.grid(row=4, column=0, padx=5, pady=5, sticky="ew")

btn_jpy = tk.Button(root, text="JPY (¥)", bg="#8659a8", fg="white", font=("Arial", 10, "bold"), command=lambda: convert("JPY"))
btn_jpy.grid(row=4, column=1, padx=5, pady=5, sticky="ew")

root.mainloop()