from decorators.accessory_decorator import AccessoryDecorator
from models.weapon import Weapon


class Scope(AccessoryDecorator):
    def __init__(self, weapon: Weapon):
        super().__init__(weapon)

    def name(self) -> str:
        return self._weapon.name()

    def weight_kg(self) -> float:
        return self._weapon.weight_kg() + 0.45

    def cost_uah(self) -> float:
        return self._weapon.cost_uah() + 6500

    def description(self) -> str:
        return self._weapon.description() + " + Scope"
