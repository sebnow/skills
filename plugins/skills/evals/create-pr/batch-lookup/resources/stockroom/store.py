import sqlite3


class Store:
    def __init__(self, conn: sqlite3.Connection):
        self.conn = conn

    def list_items(self) -> list[tuple[int, str, int]]:
        """Returns (id, name, reorder_level) for every item."""
        return self.conn.execute(
            "SELECT id, name, reorder_level FROM items ORDER BY id"
        ).fetchall()

    def stock_for(self, item_id: int) -> int:
        """Returns the units on hand for one item across all bins."""
        row = self.conn.execute(
            "SELECT COALESCE(SUM(quantity), 0) FROM bins WHERE item_id = ?",
            (item_id,),
        ).fetchone()
        return row[0]

    def stock_for_items(self, item_ids: list[int]) -> dict[int, int]:
        """Returns units on hand per item, in one query; missing items map to 0."""
        if not item_ids:
            return {}
        marks = ",".join("?" * len(item_ids))
        rows = self.conn.execute(
            f"SELECT item_id, SUM(quantity) FROM bins WHERE item_id IN ({marks}) GROUP BY item_id",
            item_ids,
        ).fetchall()
        on_hand = dict.fromkeys(item_ids, 0)
        on_hand.update(rows)
        return on_hand
