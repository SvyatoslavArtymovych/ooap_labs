from components.composite import MapComposite
from components.leaf import MapLeaf


def build_city_map() -> MapComposite:
    city = MapComposite("Lviv", 0, 0)

    center = MapComposite("Center District", 10, 5)
    sikhiv = MapComposite("Sykhiv District", 60, 10)

    # Листки в центрі
    center.add_component(MapLeaf("Rynok Square", "Place", 5, 5))
    center.add_component(MapLeaf("Opera House", "Building", 12, 8))
    center.add_component(MapLeaf("Ivan Franko Park", "Park", 20, 3))

    # Підгрупа в центрі (квартал)
    old_town = MapComposite("Old Town квартал", 3, 15)
    old_town.add_component(MapLeaf("Dominican Cathedral", "Building", 2, 2))
    old_town.add_component(MapLeaf("Armenian Street", "Road", 6, 1))
    center.add_component(old_town)

    # Листки в Сихові
    sikhiv.add_component(MapLeaf("Santa Barbara", "Church", 10, 7))
    sikhiv.add_component(MapLeaf("Sykhiv Park", "Park", 18, 4))

    city.add_component(center)
    city.add_component(sikhiv)

    return city


def main():
    root = build_city_map()

    print("=== DRAW MAP ===")
    root.draw(0, 0)

    print("\n=== FIND CHILD ===")
    target_name = "Armenian Street"
    found = root.find_child(target_name)
    print("Found:" if found else "Not found:", found.name if found else target_name)


if __name__ == "__main__":
    main()
