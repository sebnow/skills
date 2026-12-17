from stockroom import create_app
from stockroom.store import Item, Store


def client(items):
    return create_app(Store(items)).test_client()


def test_lists_items_below_threshold():
    body = client([Item("A", "Bolt", 3), Item("B", "Tie", 42)]).get("/low-stock").text
    assert "Bolt" in body
    assert "Tie" not in body


def test_marks_out_of_stock_items():
    body = client([Item("A", "Washer", 0)]).get("/low-stock").text
    assert "Out of stock" in body


def test_shows_empty_state_when_nothing_is_low():
    body = client([Item("B", "Tie", 42)]).get("/low-stock").text
    assert "Nothing is running low." in body
    assert "<table>" not in body


def test_does_not_mark_items_that_are_low_but_in_stock():
    body = client([Item("A", "Bolt", 3)]).get("/low-stock").text
    assert "Out of stock" not in body
