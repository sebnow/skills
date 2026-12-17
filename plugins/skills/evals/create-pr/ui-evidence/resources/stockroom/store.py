from dataclasses import dataclass


@dataclass
class Item:
    sku: str
    name: str
    quantity: int


class Store:
    def __init__(self, items):
        self._items = list(items)

    @classmethod
    def demo(cls):
        return cls([
            Item("A-100", "Hex bolt M6", 3),
            Item("A-101", "Washer M6", 0),
            Item("B-200", "Cable tie 200mm", 42),
        ])

    def low_stock(self, threshold):
        return [item for item in self._items if item.quantity < threshold]
