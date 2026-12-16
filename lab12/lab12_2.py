import tkinter as tk

root = tk.Tk()
root.title("Светофор")
root.geometry("500x600")

def set_color(color):
    root.configure(bg=color)

btn_red = tk.Button(root, text="Красный", bg="red", fg="white", 
                    command=lambda: set_color("red"))
btn_red.pack(pady=5, fill=tk.X)

btn_yellow = tk.Button(root, text="Жёлтый", bg="yellow", fg="black", 
                       command=lambda: set_color("yellow"))
btn_yellow.pack(pady=5, fill=tk.X)

btn_green = tk.Button(root, text="Зелёный", bg="green", fg="white", 
                      command=lambda: set_color("green"))
btn_green.pack(pady=5, fill=tk.X)

root.mainloop()