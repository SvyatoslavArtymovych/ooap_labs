class ItemInBOX:
    # (Id, Quantity, Price)
    def __init__(self, item_id: str, quantity: int, price: float):
        self.Id = item_id
        self.Quantity = int(quantity)
        self.Price = float(price)
