import random
from memento.memento import ConversationMemento


class Conversation:
    def __init__(self, dictionary: list[str] | None = None):
        self._dict = dictionary or [
            "привіт",
            "як",
            "справи",
            "сьогодні",
            "дуже",
            "круто",
            "але",
            "вибач",
            "я",
            "сказав",
            "зайве",
            "давай",
            "поїдемо",
            "в",
            "львів",
            "кава",
            "фільм",
            "пізніше",
            "ок",
            "домовились",
        ]
        self._words: list[str] = []
        self._cursor: int = 0

    def say_next(self) -> str:
        word = random.choice(self._dict)
        if self._cursor < len(self._words):
            self._words = self._words[: self._cursor]

        self._words.append(word)
        self._cursor += 1
        return word

    def text(self) -> str:
        return " ".join(self._words[: self._cursor])

    def create_memento(self) -> ConversationMemento:
        return ConversationMemento(self._words[: self._cursor], self._cursor)

    def restore(self, memento: ConversationMemento) -> None:
        self._words = memento.get_words()
        self._cursor = memento.get_cursor()

    def rollback_words(self, k: int) -> None:
        k = max(0, int(k))
        self._cursor = max(0, self._cursor - k)
