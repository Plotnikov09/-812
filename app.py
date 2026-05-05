import tkinter as tk
from tkinter import ttk, messagebox
import random
import json
import os

# Пути к файлам
QUOTES_FILE = "quotes.json"      # предопределённые цитаты
HISTORY_FILE = "history.json"    # история сгенерированных цитат


# Загрузка цитат из JSON
def load_quotes():
    if not os.path.exists(QUOTES_FILE):
        # если файла нет, создаём базовый список
        default_quotes = [
            {
                "text": "The best way to predict the future is to create it.",
                "author": "Peter Drucker",
                "topic": "Inspiration"
            },
            {
                "text": "Life is what happens when you’re busy making other plans.",
                "author": "John Lennon",
                "topic": "Life"
            },
            {
                "text": "Success is not final, failure is not fatal.",
                "author": "Winston Churchill",
                "topic": "Success"
            }
        ]
        with open(QUOTES_FILE, "w", encoding="utf-8") as f:
            json.dump({"quotes": default_quotes}, f, ensure_ascii=False, indent=2)
        return default_quotes
    with open(QUOTES_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
        return data.get("quotes", [])


# Сохранение истории в JSON
def save_history(history):
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=2)


# Загрузка истории из JSON
def load_history():
    if not os.path.exists(HISTORY_FILE):
        return []
    with open(HISTORY_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


# Добавление новой цитаты (проверка на пустые строки)
def add_quote():
    text = entry_text.get().strip()
    author = entry_author.get().strip()
    topic = entry_topic.get().strip()

    if not text:
        messagebox.showerror("Ошибка", "Текст цитаты не может быть пустым.")
        return
    if not author:
        messagebox.showerror("Ошибка", "Автор не может быть пустым.")
        return
    if not topic:
        messagebox.showerror("Ошибка", "Тема не может быть пустой.")
        return

    quote = {"text": text, "author": author, "topic": topic}
    quotes.append(quote)
    # перезапишем quotes.json при выходе

    # очистка полей
    entry_text.delete(0, "end")
    entry_author.delete(0, "end")
    entry_topic.delete(0, "end")

    # обновляем список авторов и тем в выпадающих меню
    update_comboboxes()

    messagebox.showinfo("Успех", "Цитата добавлена.")


# Обновление выпадающих списков авторов и тем
def update_comboboxes():
    unique_authors = list(set(q["author"] for q in quotes))
    unique_topics = list(set(q["topic"] for q in quotes))

    combo_author.config(values=unique_authors)
    combo_topic.config(values=unique_topics)


# Генерация случайной цитаты и обновление истории
def generate_quote():
    if not quotes:
        messagebox.showwarning("Внимание", "Список цитат пуст.")
        return

    q = random.choice(quotes)
    history.append(q)
    save_history(history)

    # обновление меток
    label_quote_text.config(text=q["text"])
    label_quote_author.config(text=f"— {q['author']}")
    label_quote_topic.config(text=f"Тема: {q['topic']}")

    # обновление списка истории
    update_history_list()


# Обновление списка истории в GUI
def update_history_list():
    list_history.delete(0, "end")
    for q in history:
        text_short = q["text"] if len(q["text"]) <= 50 else q["text"][:47] + "..."
        list_history.insert("end", f"{q['author']} – {text_short}")


# Фильтрация по автору
def filter_by_author():
    author = combo_author.get().strip()
    if not author:
        update_history_list()
        return
    filtered = [q for q in history if q["author"] == author]
    list_history.delete(0, "end")
    for q in filtered:
        text_short = q["text"] if len(q["text"]) <= 50 else q["text"][:47] + "..."
        list_history.insert("end", f"{q['author']} – {text_short}")


# Фильтрация по теме
def filter_by_topic():
    topic = combo_topic.get().strip()
    if not topic:
        update_history_list()
        return
    filtered = [q for q in history if q["topic"] == topic]
    list_history.delete(0, "end")
    for q in filtered:
        text_short = q["text"] if len(q["text"]) <= 50 else q["text"][:47] + "..."
        list_history.insert("end", f"{q['author']} – {text_short}")


# Главное окно
root = tk.Tk()
root.title("Random Quote Generator")
root.geometry("600x650")

# Загрузка данных
quotes = load_quotes()
history = load_history()

# Виджеты для отображения цитаты
frame_quote = ttk.Frame(root, padding=10)
frame_quote.pack(fill="x")

ttk.Label(frame_quote, text="Цитата:", font=("Helvetica", 14, "bold")).pack(anchor="w")
label_quote_text = ttk.Label(frame_quote, text="Нажмите кнопку для генерации.", wraplength=550, justify="center")
label_quote_text.pack(pady=5)

label_quote_author = ttk.Label(frame_quote, text="")
label_quote_author.pack()

label_quote_topic = ttk.Label(frame_quote, text="")
label_quote_topic.pack()

# Кнопка генерации
ttk.Button(root, text="Сгенерировать цитату", command=generate_quote).pack(pady=10)


# Добавление новой цитаты
frame_add = ttk.Frame(root, padding=10)
frame_add.pack(fill="x", pady=10)

ttk.Label(frame_add, text="Текст цитаты:").grid(row=0, column=0, sticky="w")
entry_text = ttk.Entry(frame_add, width=50)
entry_text.grid(row=0, column=1, padx=5)

ttk.Label(frame_add, text="Автор:").grid(row=1, column=0, sticky="w")
entry_author = ttk.Entry(frame_add, width=30)
entry_author.grid(row=1, column=1, pady=2, padx=5)

ttk.Label(frame_add, text="Тема:").grid(row=2, column=0, sticky="w")
entry_topic = ttk.Entry(frame_add, width=30)
entry_topic.grid(row=2, column=1, pady=2, padx=5)

ttk.Button(frame_add, text="Добавить цитату", command=add_quote).grid(row=3, column=0, columnspan=2, pady=5)


# Фильтрация
frame_filter = ttk.Frame(root, padding=10)
frame_filter.pack(fill="x", pady=5)

ttk.Label(frame_filter, text="Фильтр по автору:").grid(row=0, column=0, sticky="w")
combo_author = ttk.Combobox(frame_filter, values=list(set(q["author"] for q in quotes)), state="readonly")
combo_author.grid(row=0, column=1, padx=5)
ttk.Button(frame_filter, text="Фильтровать", command=filter_by_author).grid(row=0, column=2, padx=5)

ttk.Label(frame_filter, text="Фильтр по теме:").grid(row=1, column=0, sticky="w")
combo_topic = ttk.Combobox(frame_filter, values=list(set(q["topic"] for q in quotes)), state="readonly")
combo_topic.grid(row=1, column=1, padx=5)
ttk.Button(frame_filter, text="Фильтровать", command=filter_by_topic).grid(row=1, column=2, padx=5)


# История сгенерированных цитат
ttk.Label(root, text="История:", font=("Helvetica", 12, "bold")).pack(anchor="w", padx=10)
list_history = tk.Listbox(root, height=10, width=80)
list_history.pack(fill="both", expand=True, padx=10, pady=5)


# Заполнение списка истории при старте
update_history_list()
update_comboboxes()


# Перезапись quotes.json при выходе (обновлённые данные)
def on_closing():
    with open(QUOTES_FILE, "w", encoding="utf-8") as f:
        json.dump({"quotes": quotes}, f, ensure_ascii=False, indent=2)
    root.destroy()


root.protocol("WM_DELETE_WINDOW", on_closing)
root.mainloop()