from abc import ABC, abstractmethod


class Weapon(ABC):
    @abstractmethod
    def name(self) -> str: ...

    @abstractmethod
    def year(self) -> int: ...

    @abstractmethod
    def range_m(self) -> int: ...

    @abstractmethod
    def damage(self) -> int: ...

    @abstractmethod
    def weight_kg(self) -> float: ...

    @abstractmethod
    def max_weight_kg(self) -> float: ...

    @abstractmethod
    def cost_uah(self) -> float: ...

    def description(self) -> str:
        return f"{self.name()} ({self.year()})"
