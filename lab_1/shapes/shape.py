from abc import ABC, abstractmethod


class Shape(ABC):
    def __init__(self):
        print("Shape created")

    @abstractmethod
    def area(self):
        pass

    def print_area(self):
        print(f"Area: {self.area():.2f}")
