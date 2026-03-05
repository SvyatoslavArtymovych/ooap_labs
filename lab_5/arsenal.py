from models.weapon import Weapon


class Arsenal:
    def __init__(self):
        self._kits: list[Weapon] = []

    def add_kit(self, kit: Weapon) -> None:
        self._kits.append(kit)

    def kits(self) -> list[Weapon]:
        return list(self._kits)

    def most_expensive_kit(self) -> Weapon | None:
        if not self._kits:
            return None
        return max(self._kits, key=lambda k: k.cost_uah())
