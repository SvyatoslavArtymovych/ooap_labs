class SweetSet:
    def __init__(self):
        self.name = ""
        self.lollipops = 0
        self.chocolate = 0
        self.waffles = 0
        self.dragee = 0
        self.total_weight = 0
        self.price = 0

    def calculate(self, price_per_kg):
        self.total_weight = self.lollipops + self.chocolate + self.waffles + self.dragee
        self.price = round(self.total_weight * price_per_kg, 2)

    def __str__(self):
        return (
            f"\nНабір: {self.name}\n"
            f"Льодяники: {self.lollipops:.2f} кг\n"
            f"Шоколадні: {self.chocolate:.2f} кг\n"
            f"Вафлі: {self.waffles:.2f} кг\n"
            f"Драже: {self.dragee:.2f} кг\n"
            f"Загальна вага: {self.total_weight:.2f} кг\n"
            f"Ціна: {self.price:.2f} грн\n"
        )
