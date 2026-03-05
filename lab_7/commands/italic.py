from commands.base_command import Command


class ItalicCommand(Command):
    def execute(self) -> bool:
        if not self.editor.has_selection():
            return False

        self.backup()

        a, b = self.editor.sel_start, self.editor.sel_end
        sel = self.editor.text[a:b]

        if (
            a > 0
            and b < len(self.editor.text)
            and self.editor.text[a - 1] == "_"
            and self.editor.text[b] == "_"
        ):
            self.editor.text = (
                self.editor.text[: a - 1] + sel + self.editor.text[b + 1 :]
            )
            self.editor.select(a - 1, b - 1)
            return True

        self.editor.text = self.editor.text[:a] + "_" + sel + "_" + self.editor.text[b:]
        self.editor.select(a, b + 2)
        return True
