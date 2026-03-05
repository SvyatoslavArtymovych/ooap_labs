from abc import ABC, abstractmethod
from editor import Editor, EditorState


class Command(ABC):
    def __init__(self, editor: Editor):
        self.editor = editor
        self._backup: EditorState | None = None

    def backup(self) -> None:
        self._backup = self.editor.snapshot()

    def undo(self) -> None:
        if self._backup is not None:
            self.editor.restore(self._backup)

    @abstractmethod
    def execute(self) -> bool:
        raise NotImplementedError
