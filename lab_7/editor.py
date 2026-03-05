from dataclasses import dataclass


@dataclass
class EditorState:
    text: str
    cursor: int
    sel_start: int
    sel_end: int
    clipboard: str


class Editor:
    def __init__(self, text: str = ""):
        self.text = text
        self.cursor = len(text)
        self.sel_start = self.cursor
        self.sel_end = self.cursor
        self.clipboard = ""

    def snapshot(self) -> EditorState:
        return EditorState(
            self.text, self.cursor, self.sel_start, self.sel_end, self.clipboard
        )

    def restore(self, state: EditorState) -> None:
        self.text = state.text
        self.cursor = state.cursor
        self.sel_start = state.sel_start
        self.sel_end = state.sel_end
        self.clipboard = state.clipboard

    def set_cursor(self, pos: int) -> None:
        self.cursor = max(0, min(pos, len(self.text)))
        self.sel_start = self.cursor
        self.sel_end = self.cursor

    def select(self, start: int, end: int) -> None:
        start = max(0, min(start, len(self.text)))
        end = max(0, min(end, len(self.text)))
        if start > end:
            start, end = end, start
        self.sel_start, self.sel_end = start, end
        self.cursor = end

    def has_selection(self) -> bool:
        return self.sel_end > self.sel_start

    def selected_text(self) -> str:
        if not self.has_selection():
            return ""
        return self.text[self.sel_start : self.sel_end]

    def delete_selection(self) -> None:
        if not self.has_selection():
            return
        self.text = self.text[: self.sel_start] + self.text[self.sel_end :]
        self.cursor = self.sel_start
        self.sel_end = self.sel_start

    def insert_at_cursor(self, s: str) -> None:
        if self.has_selection():
            self.delete_selection()
        self.text = self.text[: self.cursor] + s + self.text[self.cursor :]
        self.cursor += len(s)
        self.sel_start = self.cursor
        self.sel_end = self.cursor

    def __str__(self) -> str:
        t = self.text
        a, b = self.sel_start, self.sel_end
        if a == b:
            return t[: self.cursor] + "|" + t[self.cursor :]
        return t[:a] + "[" + t[a:b] + "]" + t[b:]
