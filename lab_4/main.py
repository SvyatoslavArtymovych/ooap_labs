from order_calculator import OrderCalculator
from engines.fixed_engine import FixedPricingEngine
from engines.promo_engine import PromoPricingEngine


def main():
    catalog = {
        "A100": 100,
        "B200": 200,
        "C300": 300,
    }

    # abstraction
    base_engine = FixedPricingEngine(
        catalog=catalog, delivery_flat=100, free_delivery_from=1000
    )
    engine = PromoPricingEngine(base=base_engine, discount_rate=0.1)

    # realization
    calc = OrderCalculator(engine)

    # (Id, Quantity, Price)
    calc.add("A100", 1, 10)
    calc.add("X999", 1, 10)
    calc.add("B200", 1, 30)

    print("Items:")
    for it in calc.items():
        print(f"  {it.Id} x{it.Quantity} (fallback {it.Price})")

    print("Subtotal:", calc.subtotal())
    print("Delivery:", calc.delivery())
    print("Total:   ", calc.total())


if __name__ == "__main__":
    main()
