from commands.base_command import Command


class CutCommand(Command):
    def execute(self) -> bool:
        if not self.editor.has_selection():
            return False
        self.backup()
        self.editor.clipboard = self.editor.selected_text()
        self.editor.delete_selection()
        return True
