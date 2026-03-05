from abc import ABC, abstractmethod


class PricingEngine(ABC):
    @abstractmethod
    def unit_price(self, item_id: str, fallback_price: float) -> float:
        pass

    @abstractmethod
    def delivery_price(self, subtotal: float, items_count: int) -> float:
        pass
