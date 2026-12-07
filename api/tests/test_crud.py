import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from api.main import app
from api.dependencies.database import Base, get_db

SQLALCHEMY_DATABASE_URL = "sqlite://"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(autouse=True)
def setup_database():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


client = TestClient(app)


def test_users_crud():
    res = client.post(
        "/users/",
        json={"name": "Alice", "email": "alice@example.com", "role": "customer"},
    )
    assert res.status_code == 201
    user_id = res.json()["id"]

    assert len(client.get("/users/").json()) == 1
    assert client.get(f"/users/{user_id}").status_code == 200

    upd = client.put(
        f"/users/{user_id}",
        json={"name": "Alice Updated", "email": "alice@example.com", "role": "customer"},
    )
    assert upd.status_code == 200
    assert upd.json()["name"] == "Alice Updated"

    assert client.delete(f"/users/{user_id}").status_code == 204
    assert client.get(f"/users/{user_id}").status_code == 404


def test_menu_items_crud():
    res = client.post(
        "/menu-items/",
        json={
            "name": "Margherita Pizza",
            "description": "Classic tomato and mozzarella",
            "price": 12.99,
            "category": "Entree",
            "is_available": True,
        },
    )
    assert res.status_code == 201
    item_id = res.json()["id"]

    assert len(client.get("/menu-items/").json()) == 1
    assert client.get(f"/menu-items/{item_id}").status_code == 200

    upd = client.put(
        f"/menu-items/{item_id}",
        json={
            "name": "Margherita Pizza",
            "description": "Classic tomato and mozzarella",
            "price": 14.50,
            "category": "Entree",
            "is_available": True,
        },
    )
    assert upd.status_code == 200
    assert upd.json()["price"] == 14.50

    assert client.delete(f"/menu-items/{item_id}").status_code == 204
    assert client.get(f"/menu-items/{item_id}").status_code == 404


def test_customer_orders_and_order_items_crud():
    user_id = client.post(
        "/users/",
        json={"name": "Bob", "email": "bob@example.com", "role": "customer"},
    ).json()["id"]
    menu_item_id = client.post(
        "/menu-items/",
        json={
            "name": "Burger",
            "description": "Cheeseburger",
            "price": 10.0,
            "category": "Entree",
            "is_available": True,
        },
    ).json()["id"]

    order_res = client.post(
        "/customer-orders/",
        json={"user_id": user_id, "status": "pending", "total_price": 20.0},
    )
    assert order_res.status_code == 201
    order_id = order_res.json()["id"]

    oi_res = client.post(
        "/order-items/",
        json={
            "order_id": order_id,
            "menu_item_id": menu_item_id,
            "quantity": 2,
            "unit_price": 10.0,
        },
    )
    assert oi_res.status_code == 201
    oi_id = oi_res.json()["id"]

    assert client.get(f"/order-items/{oi_id}").status_code == 200
    upd_oi = client.put(
        f"/order-items/{oi_id}",
        json={
            "order_id": order_id,
            "menu_item_id": menu_item_id,
            "quantity": 3,
            "unit_price": 10.0,
        },
    )
    assert upd_oi.status_code == 200
    assert upd_oi.json()["quantity"] == 3

    upd_order = client.put(
        f"/customer-orders/{order_id}",
        json={"user_id": user_id, "status": "completed", "total_price": 30.0},
    )
    assert upd_order.status_code == 200
    assert upd_order.json()["status"] == "completed"

    assert client.delete(f"/order-items/{oi_id}").status_code == 204
    assert client.delete(f"/customer-orders/{order_id}").status_code == 204
    assert client.get(f"/customer-orders/{order_id}").status_code == 404