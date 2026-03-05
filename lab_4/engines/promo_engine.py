from engines.pricing_engine import PricingEngine


class PromoPricingEngine(PricingEngine):
    def __init__(
        self,
        base: PricingEngine,
        discount_rate: float = 0.10,
        per_item: float = 15.0,
        cap: float = 120.0,
    ):
        if discount_rate < 0 or discount_rate >= 1:
            raise ValueError("discount_rate must be in [0, 1)")
        self.base = base
        self.discount_rate = float(discount_rate)
        self.per_item = float(per_item)
        self.cap = float(cap)

    def unit_price(self, item_id: str, fallback_price: float) -> float:
        return self.base.unit_price(item_id, fallback_price)

    def delivery_price(self, subtotal: float, items_count: int) -> float:
        base_delivery = self.base.delivery_price(subtotal, items_count)
        by_count = min(self.cap, self.per_item * items_count)
        return min(base_delivery, by_count)

    def apply_discount(self, subtotal: float) -> float:
        return subtotal * (1.0 - self.discount_rate)
