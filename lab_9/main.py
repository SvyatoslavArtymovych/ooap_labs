import random
from conversation import Conversation
from memento.caretaker import Caretaker


def show(label: str, conv: Conversation, ct: Caretaker):
    print(f"\n--- {label} ---")
    print("text:", conv.text())
    print("saved states:", ct.size())


def main():
    random.seed(7)

    conv = Conversation()
    caretaker = Caretaker()

    caretaker.save(conv.create_memento())
    show("START", conv, caretaker)

    for i in range(12):
        w = conv.say_next()
        caretaker.save(conv.create_memento())
        print(f"say {i+1:02d}: {w}")

    show("AFTER 12 WORDS", conv, caretaker)

    m = caretaker.pop_steps(4)
    conv.restore(m)
    show("ROLLBACK 4 WORDS", conv, caretaker)

    for i in range(3):
        w = conv.say_next()
        caretaker.save(conv.create_memento())
        print(f"new say {i+1:02d}: {w}")

    show("AFTER NEW WORDS", conv, caretaker)

    m = caretaker.pop_steps(2)
    conv.restore(m)
    show("ROLLBACK 2 WORDS", conv, caretaker)


if __name__ == "__main__":
    main()
