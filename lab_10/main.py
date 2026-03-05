from house.classic_house import ClassicHouse
from house.house_with_garage import HouseWithGarage
from house.house_with_balcony import HouseWithBalcony
from house.house_full import FullHouse


def main():
    print("\n--- CLASSIC HOUSE ---")
    h1 = ClassicHouse()
    h1.build_house()

    print("\n--- HOUSE WITH GARAGE ---")
    h2 = HouseWithGarage()
    h2.build_house()

    print("\n--- HOUSE WITH BALCONY ---")
    h3 = HouseWithBalcony()
    h3.build_house()

    print("\n--- FULL HOUSE ---")
    h4 = FullHouse()
    h4.build_house()


if __name__ == "__main__":
    main()
