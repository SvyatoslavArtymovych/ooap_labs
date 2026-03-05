from house.base_house import HouseTemplate


class HouseWithGarage(HouseTemplate):
    def add_mansard(self):
        print("Мансарда: немає")

    def add_balcony(self):
        print("Балкон: немає")

    def add_garage(self):
        print("Додано гараж")

    def add_veranda(self):
        print("Веранда: немає")
