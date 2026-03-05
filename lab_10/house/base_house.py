from abc import ABC, abstractmethod


class HouseTemplate(ABC):
    def build_house(self):
        print("\n=== START BUILD ===")
        self.build_foundation()
        self.build_walls()
        self.build_roof()
        self.add_mansard()
        self.add_balcony()
        self.add_garage()
        self.add_veranda()
        print("=== HOUSE READY ===")

    def build_foundation(self):
        print("Фундамент побудовано")

    def build_walls(self):
        print("Зведено 2 поверхи (базовий будинок)")

    def build_roof(self):
        print("Встановлено дах")

    @abstractmethod
    def add_mansard(self):
        pass

    @abstractmethod
    def add_balcony(self):
        pass

    @abstractmethod
    def add_garage(self):
        pass

    @abstractmethod
    def add_veranda(self):
        pass
