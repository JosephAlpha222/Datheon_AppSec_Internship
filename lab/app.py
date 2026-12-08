
from flask import Flask, request, jsonify

app = Flask(__name__)

USERS = {
    "token-alice": {"id": 1001, "name": "Alice"},
    "token-bob": {"id": 1002, "name": "Bob"},
}

ORDERS = {
    501: {"id": 501, "user_id": 1001, "item": "Laptop", "amount": 850000},
    502: {"id": 502, "user_id": 1002, "item": "Mobile Phone", "amount": 420000},
    503: {"id": 503, "user_id": 1001, "item": "Monitor", "amount": 210000},
}


def authenticate():
    auth_header = request.headers.get("Authorization", "")

    if not auth_header.startswith("Bearer "):
        return None

    token = auth_header.split(" ", 1)[1]
    return USERS.get(token)


@app.route("/")
def home():
    return jsonify({
        "service": "Datheon IDOR Training API",
        "version": "1.1",
        "security": "Object-level authorization enabled",
        "endpoints": [
            "/api/orders",
            "/api/orders/<order_id>"
        ]
    })


@app.route("/api/orders")
def get_orders():
    user = authenticate()

    if not user:
        return jsonify({"error": "Unauthorized"}), 401

    # Always derive ownership from the authenticated user.
    # Never trust a client-supplied user_id for authorization.
    user_orders = [
        order for order in ORDERS.values()
        if order["user_id"] == user["id"]
    ]

    return jsonify({"orders": user_orders}), 200


@app.route("/api/orders/<int:order_id>")
def get_order(order_id):
    user = authenticate()

    if not user:
        return jsonify({"error": "Unauthorized"}), 401

    order = ORDERS.get(order_id)

    # Do not disclose whether another user's order exists.
    if not order or order["user_id"] != user["id"]:
        return jsonify({"error": "Order not found"}), 404

    return jsonify({"order": order}), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)

