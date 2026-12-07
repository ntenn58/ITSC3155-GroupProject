from . import menu_items, users, customer_orders, order_items


def load_routes(app):
    app.include_router(menu_items.router)
    app.include_router(users.router)
    app.include_router(customer_orders.router)
    app.include_router(order_items.router)