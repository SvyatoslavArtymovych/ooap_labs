# cspell:disable

from director import Director
from builders import EconomyBuilder, StandardBuilder, ExtraBuilder


def main():
    price = float(input("Введіть ціну за 1 кг (грн): "))

    print("1 - Ласунка (економ)")
    print("2 - Наминайко (стандарт)")
    print("3 - Пан Коцький (екстра)")

    choice = input("Оберіть набір: ")

    if choice == "1":
        builder = EconomyBuilder()
        name = "Ласунка"
    elif choice == "2":
        builder = StandardBuilder()
        name = "Наминайко"
    else:
        builder = ExtraBuilder()
        name = "Пан Коцький"

    director = Director(builder)
    sweet_set = director.construct(name)

    sweet_set.calculate(price)

    print(sweet_set)


if __name__ == "__main__":
    main()
