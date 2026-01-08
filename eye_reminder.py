import tkinter as tk
from tkinter import messagebox
import time

# Время в секундах между разминками (30 минут)
BREAK_INTERVAL = 30 * 60  

# Упражнения для глаз
EXERCISES = [
    "Посмотри вдаль 20 секунд",
    "Поделай круговые движения глазами",
    "Поморгай быстро 10 секунд",
    "Закрой глаза и расслабься на 20 секунд"
]

def show_reminder():
    def on_done():
        reminder.destroy()

    def on_closing():
        messagebox.showinfo("Напоминание", "Пожалуйста, сделай разминку для глаз!")

    reminder = tk.Tk()
    reminder.title("Разминка для глаз")
    reminder.geometry("400x250")
    reminder.protocol("WM_DELETE_WINDOW", on_closing)

    label = tk.Label(reminder, text="Сделай разминку для глаз!", font=("Arial", 14))
    label.pack(pady=10)

    for ex in EXERCISES:
        tk.Label(reminder, text="• " + ex, font=("Arial", 12)).pack(anchor='w', padx=20)

    tk.Button(reminder, text="Сделал разминку", command=on_done, font=("Arial", 12)).pack(pady=20)

    reminder.mainloop()

if __name__ == "__main__":
    while True:
        time.sleep(BREAK_INTERVAL)  # Ждём 30 минут
        show_reminder()             # Показываем окно