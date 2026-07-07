import tkinter as tk
from tkinter import messagebox
from theme import *
from tkinter import ttk

def build_ui(root):

    progress_label = tk.Label(
        root,
        text = "3/10",
        font = FONTS["title"],
        bg = COLORS["cards"],
        fg = COLORS["text"]
            )
    progress_label.pack(pady=(20, 10))

    progress = ttk.Progressbar(
        root,
        orient="horizontal",
        length=300,
        mode="determinate"
    )
    progress.pack(pady=(10, 0))

    card_frame = tk.Frame(
        root,
        bg = COLORS["cards"],
        width = 340,
        height = 350
            )
    card_frame.pack(pady=10)
    card_frame.pack_propagate(False)

    word_label = tk.Label(
        card_frame,
        text = "ACHIEVE",
        font = FONTS["word"],
        bg = COLORS["cards"],
        fg = COLORS["text"],
        wraplength=300,
        justify="center"
            )
    word_label.place(relx=0.5, rely=0.5, anchor="center")

    hint_btn = tk.Button(
        root,
        text = "Подсказка",
        font = FONTS["cards_menu"],
        bg = COLORS["hinit_translate"],
        fg = COLORS["text"],
        width = 20
            )
    hint_btn.pack(fill="x", pady=10, padx=10)

    translate_btn = tk.Button(
        root,
        text = "Показать перевод",
        font = FONTS["cards_menu"],
        bg = COLORS["hinit_translate"],
        fg = COLORS["text"],
        width = 20
            )
    translate_btn.pack(fill="x", padx=10)

    bottom_frame = tk.Frame(root, bg=COLORS["bg"])
    bottom_frame.pack(side="bottom", pady=25)

    unknown_btn = tk.Button(
        bottom_frame,
        text = "❌ Не знаю",
        font = FONTS["cards_menu"],
        bg = COLORS["card_unknown"],
        fg = COLORS["text"],
        width = 9,
            )
    unknown_btn.grid(row=1, column=0, padx=8)

    known_btn = tk.Button(
        bottom_frame,
        text = "✅ Знаю",
        font = FONTS["cards_menu"],
        bg = COLORS["card_known"],
        fg = COLORS["text"],
        width = 9,
            )
    known_btn.grid(row=1, column=2, padx=(8, 10))

    return {
        "word_label": word_label,
        "progress": progress,
        "counter": progress_label,
        "hint_btn": hint_btn,
        "translate_btn": translate_btn,
        "known_btn": known_btn,
        "unknown_btn": unknown_btn
    }

