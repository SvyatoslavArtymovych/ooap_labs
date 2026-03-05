from models.weapon import Weapon
from models.weapon_types import Pistol, AssaultRifle, AutomaticRifle
from decorators.scope import Scope
from decorators.night_vision import NightVision
from decorators.suppressor import Suppressor
from decorators.wear import Wear
from arsenal import Arsenal


class WeaponFacade:
    def __init__(self):
        self.arsenal = Arsenal()
        self._weapon_factories = {
            "pistol": Pistol,
            "assault": AssaultRifle,
            "auto_rifle": AutomaticRifle,
        }
        self._accessory_factories = {
            "scope": Scope,
            "night_vision": NightVision,
            "suppressor": Suppressor,
        }

    def create_weapon(self, kind: str, year: int) -> Weapon:
        kind = kind.strip().lower()
        if kind not in self._weapon_factories:
            raise ValueError(f"Unknown weapon kind: {kind}")
        return self._weapon_factories[kind](year)

    def add_accessory(self, kit: Weapon, accessory: str) -> Weapon:
        accessory = accessory.strip().lower()
        if accessory not in self._accessory_factories:
            raise ValueError(f"Unknown accessory: {accessory}")

        upgraded = self._accessory_factories[accessory](kit)

        if upgraded.weight_kg() > upgraded.max_weight_kg():
            raise ValueError(
                f"Weight limit exceeded: {upgraded.weight_kg():.2f}kg > {upgraded.max_weight_kg():.2f}kg"
            )
        return upgraded

    def add_kit_to_arsenal(self, kit: Weapon) -> None:
        self.arsenal.add_kit(kit)

    def kit_cost(self, kit: Weapon) -> float:
        return round(kit.cost_uah(), 2)

    def most_expensive_kit(self) -> Weapon | None:
        return self.arsenal.most_expensive_kit()

    def revalue_kit(self, kit: Weapon, current_year: int) -> Weapon:
        return Wear(kit, current_year=current_year)
