import tkinter as tk
from tkinter import messagebox
import random
import os

board = ['' for _ in range(9)]  
buttons = []                    
game_over = False               
player_symbol = 'X'
ai_symbol = 'O'


def start_new_game():
    """Сброс поля и начало новой игры."""
    global board, game_over
    board = ['' for _ in range(9)]
    game_over = False

    for btn in buttons:
        btn.config(text="", state="normal", bg="#e3e6ea")

    if random.choice([True, False]):
        status_label.config(text="Ваш ход (X)")
    else:
        status_label.config(text="Ход компьютера")
        root.after(500, ai_move)


def make_move(index, symbol):
    """Ставит символ на доску и обновляет интерфейс."""
    global board
    board[index] = symbol
    color = "#2563eb" if symbol == 'X' else "#dc2626"
    buttons[index].config(text=symbol, fg=color, state="disabled", bg="#ffffff")
    check_game_status()


def on_click(index):
    """Обработка клика игрока по кнопке."""
    if game_over or board[index] != '':
        return

    make_move(index, player_symbol)

    if not game_over:
        status_label.config(text="Ход компьютера")
        root.after(500, ai_move)  


def check_winner_logic(current_board):
    """Проверяет, есть ли победитель. Возвращает 'X', 'O', 'Draw' или None."""
    win_combinations = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  
        (0, 4, 8), (2, 4, 6)              
    ]
    for a, b, c in win_combinations:
        if current_board[a] == current_board[b] == current_board[c] and current_board[a] != '':
            return current_board[a]
    if '' not in current_board:
        return 'Draw'
    return None


def minimax(current_board, depth, is_maximizing):
    """Алгоритм Минимакс для поиска лучшего хода."""
    result = check_winner_logic(current_board)
    if result == ai_symbol:
        return 10 - depth
    elif result == player_symbol:
        return depth - 10
    elif result == 'Draw':
        return 0

    if is_maximizing:
        best_score = -float('inf')
        for i in range(9):
            if current_board[i] == '':
                current_board[i] = ai_symbol
                score = minimax(current_board, depth + 1, False)
                current_board[i] = ''  
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = float('inf')
        for i in range(9):
            if current_board[i] == '':
                current_board[i] = player_symbol
                score = minimax(current_board, depth + 1, True)
                current_board[i] = ''  
                best_score = min(score, best_score)
        return best_score


def ai_move():
    """Ход компьютера с использованием алгоритма Минимакс."""
    global game_over
    if game_over:
        return

    if len([x for x in board if x != '']) == 0:
        best_move = random.choice([0, 2, 4, 6, 8])
    else:
        best_score = -float('inf')
        best_move = -1
        for i in range(9):
            if board[i] == '':
                board[i] = ai_symbol
                score = minimax(board, 0, False)
                board[i] = ''  # Откат
                if score > best_score:
                    best_score = score
                    best_move = i

    if best_move != -1:
        make_move(best_move, ai_symbol)
        if not game_over:
            status_label.config(text="Ваш ход (X)")


def check_game_status():
    """Проверяет статус игры и записывает результат."""
    global game_over
    winner = check_winner_logic(board)
    
    if winner:
        game_over = True
        if winner == 'Draw':
            status_label.config(text="Ничья!")
            save_result("Ничья")
        elif winner == player_symbol:
            status_label.config(text="Вы победили!")
            save_result("Победа игрока")
        else:
            status_label.config(text="Компьютер победил!")
            save_result("Победа компьютера")


def save_result(result):
    """Сохраняет результат в файл."""
    try:
        with open("tictactoe_results.txt", "a", encoding="utf-8") as f:
            f.write(f"{result}\n")
    except Exception as e:
        messagebox.showerror("Ошибка", f"Не удалось сохранить: {e}")


def show_stats():
    """Читает статистику из файла и показывает её."""
    if not os.path.exists("tictactoe_results.txt"):
        messagebox.showinfo("Статистика", "Пока нет сыгранных партий.")
        return

    try:
        with open("tictactoe_results.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()

        player_wins = lines.count("Победа игрока\n")
        ai_wins = lines.count("Победа компьютера\n")
        draws = lines.count("Ничья\n")
        
        stats_text = (
            f"Всего игр: {len(lines)}\n\n"
            f"Победы игрока: {player_wins}\n"
            f"Победы ИИ: {ai_wins}\n"
            f"Ничьи: {draws}"
        )
        messagebox.showinfo("Статистика", stats_text)
    except Exception as e:
        messagebox.showerror("Ошибка", f"Ошибка чтения файла: {e}")


root = tk.Tk()
root.title("Крестики-нолики (AI)")
root.geometry("350x450")
root.configure(bg="#f4f6f9")
root.resizable(False, False)

status_label = tk.Label(
    root, text="Ход компьютера", font=("Arial", 14, "bold"), bg="#f4f6f9"
)
status_label.pack(pady=15)

board_frame = tk.Frame(root, bg="#f4f6f9")
board_frame.pack()

for i in range(9):
    btn = tk.Button(
        board_frame, text="", font=("Arial", 24, "bold"),
        width=3, height=1, bg="#e3e6ea", relief="flat",
        command=lambda index=i: on_click(index)
    )
    row = i // 3
    col = i % 3
    btn.grid(row=row, column=col, padx=3, pady=3)
    buttons.append(btn)

bottom_frame = tk.Frame(root, bg="#f4f6f9")
bottom_frame.pack(pady=20)

new_game_btn = tk.Button(
    bottom_frame, text="Новая", font=("Arial", 12, "bold"),
    bg="#3b82f6", fg="white", width=10, relief="flat",
    command=start_new_game
)
new_game_btn.grid(row=0, column=0, padx=10)

stats_btn = tk.Button(
    bottom_frame, text="Стата", font=("Arial", 12, "bold"),
    bg="#10b981", fg="white", width=10, relief="flat",
    command=show_stats
)
stats_btn.grid(row=0, column=1, padx=10)

start_new_game()
root.mainloop()