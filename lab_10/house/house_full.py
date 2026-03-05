from house.base_house import HouseTemplate


class FullHouse(HouseTemplate):
    def add_mansard(self):
        print("Додано мансарду")

    def add_balcony(self):
        print("Додано балкон")

    def add_garage(self):
        print("Додано гараж")

    def add_veranda(self):
        print("Додано веранду")
