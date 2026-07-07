import tkinter as tk
from tkinter import messagebox
from deck import Deck
from flashcards import Flashcard
from flashcards_ui import *
from res import *
from theme import *

class FlashcardApp():
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("FlashCards")
        self.root.geometry("400x750")
        self.root.resizable(False, False)
        self.root.configure(bg=COLORS["bg"])

        self._deck = self._create_deck()
        self.__showing_answer = False

        self.widgets = build_ui(self.root)

        self.widgets["hint_btn"].config(command=self.show_hint)
        self.widgets["translate_btn"].config(command=self.show_transition)
        self.widgets["known_btn"].config(command=self.mark_known)
        self.widgets["unknown_btn"].config(command=self.mark_unknown)

        self.load_card()



    def _create_deck(self):
        words = [
            ("attitude", "отношение", "мнение или взгляд на что-либо"),
            ("behavior", "поведение", "то, как человек себя ведёт"),
            ("complain", "жаловаться", "выражать недовольство"),
            ("encourage", "поддерживать", "вдохновлять или мотивировать"),
            ("feature", "особенность", "характерная черта"),
            ("increase", "увеличивать", "делать больше"),
            ("purpose", "цель", "причина или намерение что-то сделать"),
            ("require", "требовать", "быть необходимым"),
            ("schedule", "расписание", "план по времени"),
            ("succeed", "добиться успеха", "достичь желаемого результата")
        ]

        deck = Deck("Английский В1")

        for word, translation, hinit in words:
            deck.add_card(Flashcard(word,translation,hinit))
        deck.reset()
        return deck

    def load_card(self):
        card = self._deck.current_card()
        self.widgets["word_label"].config(
            text=card.get_word()
        )
        self.widgets["counter"].config(
            text=f"{self._deck.card_number()}/{self._deck.total_cards()}"
        )
        self.update_progress()
        self._showing_answer = False

    def show_hint(self):
        card = self._deck.current_card()
        current_text = self.widgets["word_label"].cget("text")

        if current_text == card.get_hinit():
            self.widgets["word_label"].config(text=card.get_word(), font = FONTS["word"])

        else:
            self.widgets["word_label"].config(text=card.get_hinit(), font = FONTS["word_small"])

    def show_transition(self):
        card = self._deck.current_card()
        current_text = self.widgets["word_label"].cget("text")

        if current_text == card.get_transition():
            self.widgets["word_label"].config(text=card.get_word(), font = FONTS["word"])

        else:
            self.widgets["word_label"].config(text=card.get_transition(), font = FONTS["word_small"])

    def mark_known(self):
        card = self._deck.current_card()
        card.mark_known()
        self.next_card()

    def mark_unknown(self):
        card = self._deck.current_card()
        card.mark_unknown()
        self.next_card()

    def next_card(self):
        if self._deck.is_finished():
            self.show_results()
            return
        self._deck.next_card()
        self.load_card()

    def show_results(self):

        known = self._deck.count_known()
        unknown = self._deck.count_unknown()
        percent = self._deck.get_score_percent()
        message = (f"Модуль пройден.\n"
                                    f" Известно: {known}\n"
                                    f"Неизвестно: {unknown}\n"
                                    f"Успех:{percent}%")

        self.widgets["word_label"].config(text=message, font = FONTS["word_small"])

        #отключить кнопки лучше

    def update_progress(self):
        current = self._deck.card_number()
        total = self._deck.total_cards()
        percent = (current / total) * 100
        self.widgets["progress"]["value"] = percent

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = FlashcardApp()
    app.run()









