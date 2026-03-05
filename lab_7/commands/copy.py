from commands.base_command import Command


class CopyCommand(Command):
    def execute(self) -> bool:
        self.backup()
        self.editor.clipboard = self.editor.selected_text()
        return True
