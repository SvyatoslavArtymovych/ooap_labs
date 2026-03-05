from shapes import Square, Rectangle, Circle


def main():
    square = Square(4)
    square.print_area()

    rect = Rectangle(3, 5)
    rect.print_area()

    circle = Circle(6)
    circle.print_area()


if __name__ == "__main__":
    main()
