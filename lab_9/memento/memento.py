class ConversationMemento:
    def __init__(self, words_snapshot: list[str], cursor: int):
        self._words = list(words_snapshot)
        self._cursor = int(cursor)

    def get_words(self) -> list[str]:
        return list(self._words)

    def get_cursor(self) -> int:
        return self._cursor
