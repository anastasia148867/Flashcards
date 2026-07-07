class Flashcard:
    def __init__(self, word, transition, hinit):
        self.word = word
        self.transition = transition
        self.hinit = hinit
        self.known = False

    def get_word(self):
        return self.word

    def get_transition(self):
        return self.transition

    def get_hinit(self):
        return self.hinit

    def mark_known(self):
        self.known = True

    def mark_unknown(self):
        self.known = False

    def is_known(self):
        return self.known

if __name__ == "__main__":
    card = Flashcard("ephemeral", "мимолетный", "краткосрочный, временный")

    print(card.get_word())
    print(card.get_transition())
    print(card.is_known())
    print(card)

    card.mark_known()
    print(card.is_known())
    print(card)