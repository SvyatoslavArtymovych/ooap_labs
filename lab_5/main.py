from facade import WeaponFacade


def main():
    f = WeaponFacade()

    kit1 = f.create_weapon("assault", 2018)
    kit1 = f.add_accessory(kit1, "scope")
    kit1 = f.add_accessory(kit1, "suppressor")
    f.add_kit_to_arsenal(kit1)

    kit2 = f.create_weapon("pistol", 2012)
    kit2 = f.add_accessory(kit2, "suppressor")
    f.add_kit_to_arsenal(kit2)

    kit3 = f.create_weapon("auto_rifle", 2021)
    kit3 = f.add_accessory(kit3, "night_vision")
    kit3 = f.add_accessory(kit3, "scope")
    f.add_kit_to_arsenal(kit3)

    print("ARSENAL")
    for i, k in enumerate(f.arsenal.kits(), start=1):
        print(
            f"{i}. {k.description()} | weight={k.weight_kg():.2f}kg | cost={k.cost_uah():.2f} UAH"
        )

    best = f.most_expensive_kit()
    print("\nMOST EXPENSIVE KIT")
    if best:
        print(f"{best.description()} | cost={best.cost_uah():.2f} UAH")

    current_year = 2026
    print(f"\nREVALUATION (wear, {current_year})")
    for i, k in enumerate(f.arsenal.kits(), start=1):
        revalued = f.revalue_kit(k, current_year=current_year)
        print(f"{i}. {k.description()} => {revalued.cost_uah():.2f} UAH")


if __name__ == "__main__":
    main()
