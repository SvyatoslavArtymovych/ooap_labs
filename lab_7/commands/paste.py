from commands.base_command import Command


class PasteCommand(Command):
    def execute(self) -> bool:
        if self.editor.clipboard == "":
            return False
        self.backup()
        self.editor.insert_at_cursor(self.editor.clipboard)
        return True
