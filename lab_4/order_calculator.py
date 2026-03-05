from models.item_in_box import ItemInBOX
from engines.promo_engine import (
    PromoPricingEngine,
)


class OrderCalculator:
    def __init__(self, engine):
        self.engine = engine
        self._items = []

    def add_item(self, item: ItemInBOX):
        self._items.append(item)

    def add(self, item_id: str, quantity: int, price: float):
        self.add_item(ItemInBOX(item_id, quantity, price))

    def items(self):
        return list(self._items)

    def subtotal(self) -> float:
        s = 0.0
        for it in self._items:
            unit = self.engine.unit_price(it.Id, it.Price)
            s += unit * it.Quantity

        if isinstance(self.engine, PromoPricingEngine):
            s = self.engine.apply_discount(s)

        return round(s, 2)

    def delivery(self) -> float:
        subtotal = self.subtotal()
        items_count = sum(i.Quantity for i in self._items)
        return round(self.engine.delivery_price(subtotal, items_count), 2)

    def total(self) -> float:
        return round(self.subtotal() + self.delivery(), 2)
