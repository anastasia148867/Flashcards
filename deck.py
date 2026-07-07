import random
from flashcards import Flashcard

class Deck():
    def __init__(self, title):
        self.__title = title
        self.__cards = []
        self.__current_index = 0

    def add_card(self, card: Flashcard):
        self.__cards.append(card)

    def add_cards(self, cards: list):
        for card in cards:
            self.add_card(card)

    def current_card(self):
        if not self.__cards:
            raise ValueError("Колода пустая")
        return self.__cards[self.__current_index]

    def next_card(self):
        if self.__current_index < len(self.__cards) - 1:
            self.__current_index += 1
            return True
        return False

    def is_finished(self):
        return self.__current_index >= len(self.__cards) - 1

    def card_number(self):
        return self.__current_index + 1

    def total_cards(self):
        return len(self.__cards)

    def shuffle(self):
        random.shuffle(self.__cards)

    def reset(self):
        self.__current_index = 0
        for card in self.__cards:
            card.mark_unknown()
            self.shuffle()

    def count_known(self):
        return sum(1 for c in self.__cards if c.is_known())

    def count_unknown(self):
        return sum(1 for c  in self.__cards if not c.is_known())

    def get_score_percent(self):
        seen = self.card_number()
        if seen == 0:
            return 0
        return  round(self.count_known() / seen * 100)

    def get_title(self):
        return self.__title

    def __str__(self):
        return f"Deck '{self.__title}' ({len(self.__cards)} карточек)"





