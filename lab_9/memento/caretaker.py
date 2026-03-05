class Caretaker:
    def __init__(self):
        self._history = []

    def save(self, memento) -> None:
        self._history.append(memento)

    def pop_steps(self, steps: int):
        if not self._history:
            return None

        steps = max(1, int(steps))

        for _ in range(steps):
            if len(self._history) > 1:
                self._history.pop()

        return self._history[-1] if self._history else None

    def size(self) -> int:
        return len(self._history)
