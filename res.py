import tkinter as tk
from deck import Deck
from app import FlashcardApp
from deck import Deck
from flashcards import Flashcard
from flashcards_ui import *

def show_results(self):
    res = tk.Toplevel(self.root)
    res.title("Статистика")

    known = self.deck.count_known()
    unknown = self.deck.count_unknown()
    percent = self.deck.get_score_percent()
    all = self.deck.card_number()

    stats_label = tk.Label(res, text=f""
                       f"Статистика"
                       f"Известно:{known}"
                       f"Неизвестно:{unknown}"
                       f"Результат:{percent}%"
                       f"Всего слов:{all}", font=("Inter", 36))

    stats_label.pack(padx=20, pady=20)

    restart_btn = tk.Button(res, text="Начать заново", font=("Inter", 24), command=self.restart)
    restart_btn.pack(pady=20)

