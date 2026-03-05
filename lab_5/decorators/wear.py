from decorators.accessory_decorator import AccessoryDecorator
from models.weapon import Weapon


class Wear(AccessoryDecorator):
    def __init__(self, weapon: Weapon, current_year: int):
        super().__init__(weapon)
        self._current_year = int(current_year)

    def name(self) -> str:
        return self._weapon.name()

    def weight_kg(self) -> float:
        return self._weapon.weight_kg()

    def cost_uah(self) -> float:
        age = max(0, self._current_year - self._weapon.year())
        factor = 1.0 - 0.1 * age
        if factor < 0.30:
            factor = 0.30
        return round(self._weapon.cost_uah() * factor, 2)

    def description(self) -> str:
        return self._weapon.description() + f" (Wear->{self._current_year})"
