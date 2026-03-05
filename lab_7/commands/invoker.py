from commands.base_command import Command


class Invoker:
    def __init__(self):
        self._history: list[Command] = []

    def run(self, cmd: Command) -> None:
        changed = cmd.execute()
        if changed:
            self._history.append(cmd)

    def undo(self) -> None:
        if not self._history:
            return
        cmd = self._history.pop()
        cmd.undo()
