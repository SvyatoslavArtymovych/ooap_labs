from editor import Editor
from commands.invoker import Invoker
from commands.copy import CopyCommand
from commands.cut import CutCommand
from commands.paste import PasteCommand
from commands.italic import ItalicCommand


def show(step: str, ed: Editor) -> None:
    print(f"\n--- {step} ---")
    print("TEXT:      ", str(ed))
    print(
        f"cursor={ed.cursor} sel=({ed.sel_start},{ed.sel_end}) clipboard='{ed.clipboard}'"
    )


def main():
    invoker = Invoker()

    editor = Editor("Hello world! This is a notepad demo.")
    show("START", editor)

    # "Hello world!..." -> "Hello _world_!..."
    editor.select(6, 11)  # world
    show("Select 'world'", editor)

    invoker.run(ItalicCommand(editor))
    show("Italic('world')", editor)

    invoker.run(CopyCommand(editor))
    show("Copy selection", editor)

    editor.set_cursor(len(editor.text))
    show("Cursor to end", editor)

    invoker.run(PasteCommand(editor))
    show("Paste at end", editor)

    idx = editor.text.find("notepad")
    editor.select(idx, idx + len("notepad"))
    show("Select 'notepad'", editor)

    invoker.run(CutCommand(editor))
    show("Cut('notepad')", editor)

    editor.set_cursor(0)
    show("Cursor to start", editor)

    invoker.run(PasteCommand(editor))
    show("Paste at start (clipboard has 'notepad')", editor)

    invoker.undo()
    show("UNDO #1 (undo paste at start)", editor)

    invoker.undo()
    show("UNDO #2 (undo cut 'notepad')", editor)

    invoker.undo()
    show("UNDO #3 (undo paste at end)", editor)

    invoker.undo()
    show("UNDO #4 (undo copy)", editor)


if __name__ == "__main__":
    main()
