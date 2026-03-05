from abc import ABC
from models.weapon import Weapon


class AccessoryDecorator(Weapon, ABC):
    def __init__(self, weapon: Weapon):
        self._weapon = weapon

    def year(self) -> int:
        return self._weapon.year()

    def range_m(self) -> int:
        return self._weapon.range_m()

    def damage(self) -> int:
        return self._weapon.damage()

    def max_weight_kg(self) -> float:
        return self._weapon.max_weight_kg()
