from flask import Flask, render_template

from .store import Store


def create_app(store=None):
    app = Flask(__name__)
    store = store or Store.demo()

    @app.get("/low-stock")
    def low_stock():
        items = store.low_stock(threshold=5)
        return render_template("low_stock.html", items=items)

    return app
