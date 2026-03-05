from house.base_house import HouseTemplate


class HouseWithBalcony(HouseTemplate):
    def add_mansard(self):
        print("Мансарда: немає")

    def add_balcony(self):
        print("Додано балкон")

    def add_garage(self):
        print("Гараж: немає")

    def add_veranda(self):
        print("Веранда: немає")
