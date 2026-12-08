
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import app


def test_unauthenticated_request_is_rejected():
    client = app.test_client()

    response = client.get("/api/orders/501")

    assert response.status_code == 401


def test_user_can_access_own_order():
    client = app.test_client()

    response = client.get(
        "/api/orders/501",
        headers={"Authorization": "Bearer token-alice"}
    )

    assert response.status_code == 200
    assert response.get_json()["order"]["user_id"] == 1001


def test_user_cannot_access_another_users_order():
    client = app.test_client()

    response = client.get(
        "/api/orders/502",
        headers={"Authorization": "Bearer token-alice"}
    )

    assert response.status_code == 404


def test_user_id_parameter_cannot_expose_another_users_orders():
    client = app.test_client()

    response = client.get(
        "/api/orders?user_id=1002",
        headers={"Authorization": "Bearer token-alice"}
    )

    assert response.status_code == 200

    orders = response.get_json()["orders"]

    assert len(orders) == 2
    assert all(order["user_id"] == 1001 for order in orders)


def test_user_cannot_access_another_users_order_in_reverse():
    client = app.test_client()

    response = client.get(
        "/api/orders/501",
        headers={"Authorization": "Bearer token-bob"}
    )

    assert response.status_code == 404


def test_user_can_access_own_order_in_reverse():
    client = app.test_client()

    response = client.get(
        "/api/orders/502",
        headers={"Authorization": "Bearer token-bob"}
    )

    assert response.status_code == 200
    assert response.get_json()["order"]["user_id"] == 1002
