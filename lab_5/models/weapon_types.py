from models.weapon import Weapon


class BaseWeapon(Weapon):
    def __init__(
        self,
        name: str,
        year: int,
        range_m: int,
        damage: int,
        weight_kg: float,
        max_weight_kg: float,
        cost_uah: float,
    ):
        self._name = name
        self._year = int(year)
        self._range = int(range_m)
        self._damage = int(damage)
        self._weight = float(weight_kg)
        self._max_weight = float(max_weight_kg)
        self._cost = float(cost_uah)

    def name(self) -> str:
        return self._name

    def year(self) -> int:
        return self._year

    def range_m(self) -> int:
        return self._range

    def damage(self) -> int:
        return self._damage

    def weight_kg(self) -> float:
        return self._weight

    def max_weight_kg(self) -> float:
        return self._max_weight

    def cost_uah(self) -> float:
        return self._cost


class Pistol(BaseWeapon):
    def __init__(self, year: int):
        super().__init__(
            "Pistol",
            year,
            range_m=50,
            damage=40,
            weight_kg=1.0,
            max_weight_kg=2.0,
            cost_uah=18000,
        )


class AssaultRifle(BaseWeapon):
    def __init__(self, year: int):
        super().__init__(
            "Assault Rifle",
            year,
            range_m=400,
            damage=75,
            weight_kg=3.6,
            max_weight_kg=6.0,
            cost_uah=52000,
        )


class AutomaticRifle(BaseWeapon):
    def __init__(self, year: int):
        super().__init__(
            "Automatic Rifle",
            year,
            range_m=600,
            damage=85,
            weight_kg=4.2,
            max_weight_kg=7.0,
            cost_uah=69000,
        )
