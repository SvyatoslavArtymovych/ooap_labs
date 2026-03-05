from engines.pricing_engine import PricingEngine


class FixedPricingEngine(PricingEngine):
    def __init__(
        self,
        catalog: dict,
        delivery_flat: float = 80.0,
        free_delivery_from: float = 1000.0,
    ):
        self.catalog = dict(catalog)
        self.delivery_flat = float(delivery_flat)
        self.free_from = float(free_delivery_from)

    def unit_price(self, item_id: str, fallback_price: float) -> float:
        return float(self.catalog.get(item_id, fallback_price))

    def delivery_price(self, subtotal: float, items_count: int) -> float:
        return 0.0 if subtotal >= self.free_from else self.delivery_flat
