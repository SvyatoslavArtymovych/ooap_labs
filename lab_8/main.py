from geography.geo_node import GeoNode
from geography.geo_tree import GeoTree


def build_tree():
    ukraine = GeoNode("Ukraine")

    lviv_obl = GeoNode("Lviv Oblast")
    kyiv_obl = GeoNode("Kyiv Oblast")

    ukraine.add_child(lviv_obl)
    ukraine.add_child(kyiv_obl)

    lviv_district = GeoNode("Lviv district")
    drohobych_district = GeoNode("Drohobych district")
    bucha_district = GeoNode("Bucha district")

    lviv_obl.add_child(lviv_district)
    lviv_obl.add_child(drohobych_district)
    kyiv_obl.add_child(bucha_district)

    lviv_city = GeoNode("Lviv")
    truskavets = GeoNode("Truskavets")
    bucha = GeoNode("Bucha")

    lviv_district.add_child(lviv_city)
    drohobych_district.add_child(truskavets)
    bucha_district.add_child(bucha)

    lviv_city.add_child(GeoNode("Shevchenko Street"))
    lviv_city.add_child(GeoNode("Franko Street"))
    bucha.add_child(GeoNode("Central Street"))

    return GeoTree(ukraine)


def main():
    tree = build_tree()

    iterator = tree.create_iterator()

    print("=== BFS ITERATION ===")

    while not iterator.is_done():
        node = iterator.next()
        print(node.name)


if __name__ == "__main__":
    main()
