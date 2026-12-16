from stockroom.store import Store


def low_stock(store: Store) -> list[tuple[str, int]]:
    """Returns (name, on_hand) for items at or below their reorder level."""
    items = store.list_items()
    on_hand = store.stock_for_items([item_id for item_id, _, _ in items])
    return [
        (name, on_hand[item_id])
        for item_id, name, reorder_level in items
        if on_hand[item_id] <= reorder_level
    ]
