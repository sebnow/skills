import sqlite3

from stockroom.report import low_stock
from stockroom.store import Store


def make_store() -> Store:
    conn = sqlite3.connect(":memory:")
    conn.executescript(
        """
        CREATE TABLE items (id INTEGER PRIMARY KEY, name TEXT, reorder_level INTEGER);
        CREATE TABLE bins (item_id INTEGER, quantity INTEGER);
        INSERT INTO items VALUES (1, 'bolts', 10), (2, 'nuts', 5), (3, 'washers', 0);
        INSERT INTO bins VALUES (1, 4), (1, 3), (2, 20);
        """
    )
    return Store(conn)


def test_low_stock():
    assert low_stock(make_store()) == [("bolts", 7), ("washers", 0)]


def test_stock_for_items():
    assert make_store().stock_for_items([1, 2, 3]) == {1: 7, 2: 20, 3: 0}
